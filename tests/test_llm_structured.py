"""Lenient JSON extraction and the repair loop around schema-constrained calls."""

from __future__ import annotations

import json

import pytest
from pydantic import BaseModel

from comic_factory.llm.client import FakeLLM
from comic_factory.llm.structured import extract_json_object, request_model


class Line(BaseModel):
    text: str


def test_extract_json_object_plain_and_fenced():
    assert extract_json_object('{"text": "hello"}') == {"text": "hello"}
    fenced = '```json\n{"text": "hello"}\n```'
    assert extract_json_object(fenced) == {"text": "hello"}


def test_extract_json_object_repairs_unescaped_quotes():
    raw = '{"source_quote": ""Run, little one," said the wolf. "The forest is deep."", "beat": "dialogue"}'
    data = extract_json_object(raw)
    assert data["source_quote"] == '"Run, little one," said the wolf. "The forest is deep."'
    assert data["beat"] == "dialogue"


def test_extract_json_object_keeps_escaped_quotes():
    raw = '{"text": "He said \\"hi\\" loudly"}'
    assert extract_json_object(raw)["text"] == 'He said "hi" loudly'


def test_extract_json_object_accepts_raw_newlines():
    raw = '{"text": "line one\nline two"}'
    assert extract_json_object(raw)["text"] == "line one\nline two"


def test_extract_json_object_does_not_swallow_truncated_answers():
    with pytest.raises(json.JSONDecodeError):
        extract_json_object('{"panels": [{"id": "panel-001"')
    with pytest.raises(json.JSONDecodeError):
        extract_json_object('{"text": "unfinished')


def test_request_model_accepts_unescaped_quotes_without_a_retry():
    llm = FakeLLM(script={"probe": '{"text": ""Good morning," she said."}'})
    line = request_model(llm, Line, system="sys", user="user", stage="probe")
    assert line.text == '"Good morning," she said.'
    assert [stage for stage, _, _ in llm.calls] == ["probe"]
