"""Image-generation backends.

Exports are lazy so importing ``comic_factory.imagegen`` does not pull in the
vendored image-forge modules (or ``openai``) unless a backend is actually used.
"""

from __future__ import annotations

from importlib import import_module

__all__ = [
    "ImageBackend",
    "ImageForgeBackend",
    "ImageOutcome",
    "ImageRequest",
    "PlaceholderBackend",
    "build_image_backend",
]

_EXPORTS = frozenset(__all__)


def __getattr__(name: str):
    if name in _EXPORTS:
        forge = import_module(f"{__name__}.forge")
        value = getattr(forge, name)
        globals()[name] = value
        return value
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
