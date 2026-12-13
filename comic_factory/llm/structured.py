"""Schema-constrained model calls with bounded repair.

Agents never parse prose. A call either returns a validated Pydantic model or
raises `StructuredOutputError`; the caller records the error and stops. The
repair loop is capped (default two corrections), so a confused model cannot
consume an unbounded number of requests.
"""

from __future__ import annotations

import json
from typing import Any, Callable, Type, TypeVar

from pydantic import BaseModel, ValidationError

from .client import LLMClient, LLMError

ModelT = TypeVar("ModelT", bound=BaseModel)

_MAX_ERROR_CHARS = 1800
_MAX_JSON_REPAIRS = 500


class StructuredOutputError(LLMError):
    """The model did not produce JSON that satisfies the contract."""


def _last_unescaped_quote(text: str, before: int) -> int:
    """Index of the last ``"`` before `before` that is not backslash-escaped."""
    index = before - 1
    while index >= 0:
        if text[index] == '"':
            backslashes = 0
            cursor = index - 1
            while cursor >= 0 and text[cursor] == "\\":
                backslashes += 1
                cursor -= 1
            if backslashes % 2 == 0:
                return index
        index -= 1
    return -1


def _repair_stray_quote(
    text: str, error: json.JSONDecodeError
) -> str | None:
    """Escape the unescaped quote the parser tripped over, if there is one.

    Models sometimes copy quoted dialogue into a string value verbatim
    (``"source_quote": ""Run!" she said."``). The parser reads the first inner
    quote as the end of the value and then reports a misleading delimiter
    error. Escaping that quote lets the value continue; the next round fixes
    the following one. Truncated answers cannot be repaired here: their error
    sits at the end of the text (or is an unterminated string), so `None` is
    returned and the error propagates to the repair loop.
    """
    if not error.msg.startswith("Expecting "):
        return None
    if error.pos >= len(text):
        return None
    quote = _last_unescaped_quote(text, error.pos)
    if quote < 0:
        return None
    return text[:quote] + "\\" + text[quote:]


def _loads_with_repair(text: str) -> Any:
    """Parse JSON, tolerating the mistakes models make most often.

    ``strict=False`` accepts raw newlines and tabs inside strings. Unescaped
    quotes inside string values are repaired one at a time, so a description
    that quotes a line of the source story still parses.
    """
    current = text
    last_error: json.JSONDecodeError | None = None
    for _ in range(_MAX_JSON_REPAIRS):
        try:
            return json.loads(current, strict=False)
        except json.JSONDecodeError as exc:
            last_error = exc
            repaired = _repair_stray_quote(current, exc)
            if repaired is None:
                raise
            current = repaired
    assert last_error is not None
    raise last_error


def extract_json_object(raw: str) -> dict[str, Any]:
    """Pull the outermost JSON object out of a model answer.

    Models sometimes wrap JSON in ```json fences or add a sentence before it.
    Anything that is not an object (a bare list, prose) is rejected.
    """
    text = (raw or "").strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[-1]
        if text.rstrip().endswith("```"):
            text = text.rstrip()[:-3]
        text = text.strip()
        if text.lower().startswith("json"):
            text = text[4:].lstrip()
    if not text.startswith("{"):
        start = text.find("{")
        end = text.rfind("}")
        if start == -1 or end <= start:
            raise StructuredOutputError(
                f"the model returned no JSON object (began with {text[:80]!r})"
            )
        text = text[start : end + 1]
    data = _loads_with_repair(text)
    if not isinstance(data, dict):
        raise StructuredOutputError("the model returned JSON that is not an object")
    return data


def _instruction(system: str, schema: Type[BaseModel]) -> str:
    schema_json = json.dumps(schema.model_json_schema(), ensure_ascii=False)
    return (
        f"{system.strip()}\n\n"
        "OUTPUT CONTRACT\n"
        "Return one JSON object and nothing else: no markdown, no commentary. "
        "It must validate against this JSON Schema. Do not add fields that are "
        "not in the schema; unknown fields are rejected. Every double quote "
        'inside a string value must be escaped as \\" (for example when a '
        "description quotes a line of source text); never paste unescaped "
        "quotation marks into a value.\n"
        f"{schema_json}"
    )


def request_model(
    client: LLMClient,
    schema: Type[ModelT],
    *,
    system: str,
    user: str,
    stage: str,
    key: str = "",
    images: tuple[str, ...] = (),
    temperature: float = 0.2,
    max_tokens: int = 8000,
    max_repairs: int = 2,
    extra_check: Callable[[ModelT], None] | None = None,
) -> ModelT:
    """Ask for `schema` and validate it, repairing the answer at most twice.

    `extra_check` adds cross-object rules the schema cannot express (for
    example "every panel id must exist in the storyboard"). It raises
    ``ValueError`` with a message the repair loop feeds back to the model.
    """
    instruction = _instruction(system, schema)
    attempt_user = user
    last_error: Exception | None = None

    for attempt in range(max_repairs + 1):
        raw = client.complete(
            instruction,
            attempt_user,
            stage=stage,
            key=key,
            json_mode=True,
            images=images,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        try:
            data = extract_json_object(raw)
            model = schema.model_validate(data)
            if extra_check is not None:
                extra_check(model)
            return model
        except (json.JSONDecodeError, ValidationError, StructuredOutputError, ValueError) as exc:
            last_error = exc
            detail = str(exc)
            if isinstance(exc, ValidationError):
                detail = json.dumps(exc.errors(include_url=False), default=str)
            detail = detail[:_MAX_ERROR_CHARS]
            attempt_user = (
                f"{user}\n\n"
                f"Your previous answer was rejected by schema validation "
                f"(attempt {attempt + 1}):\n{detail}\n"
                "Fix exactly these problems and return the full corrected JSON "
                "object. Do not omit fields that were valid. Make sure every "
                'double quote inside a string value is escaped as \\" and that '
                "the answer does not stop before the closing brace."
            )

    raise StructuredOutputError(
        f"{stage}: no valid {schema.__name__} after {max_repairs + 1} attempts: "
        f"{last_error}"
    ) from last_error
