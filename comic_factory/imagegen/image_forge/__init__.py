"""Vendored image-forge library.

This package is a copy of the standalone ``image-forge`` project, made part of
Comic Factory so live image generation has no external folder dependency. The
only code changes are package-relative imports; ``config.py``, ``generate.py``,
``prompts.py`` and ``postprocess.py`` keep their public API.

Comic Factory uses ``generate.Job``, ``prompts.Subject`` and
``generate.generate_one`` through ``comic_factory.imagegen.forge``. The bundled
``settings.yaml`` and ``examples/`` support the original batch CLI
(``python -m comic_factory.imagegen.image_forge.generate --list``); Comic
Factory itself builds jobs directly and does not load that settings file.

Requirements are already covered by the project: ``openai``, ``python-dotenv``,
``pyyaml``, ``pillow`` and ``numpy``.
"""

from __future__ import annotations

from importlib import import_module

__all__ = ["config", "generate", "postprocess", "prompts"]

_SUBMODULES = frozenset(__all__)


def __getattr__(name: str):
    """Import a submodule lazily so ``python -m ...generate`` stays clean."""
    if name in _SUBMODULES:
        module = import_module(f"{__name__}.{name}")
        globals()[name] = module
        return module
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
