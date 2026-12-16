"""Lazy symbol resolver preventing circular imports across classes."""

from __future__ import annotations

import importlib
from typing import Any


class LazySymbol:
    """Resolve ``module.attr`` lazily on first attribute access or call."""

    __slots__ = ("_attr", "_mod", "_resolved")

    def __init__(self, module_name: str, attr_name: str) -> None:
        self._mod = module_name
        self._attr = attr_name
        self._resolved: Any = None

    def _get(self) -> Any:
        if self._resolved is None:
            self._resolved = getattr(importlib.import_module(self._mod), self._attr)
        return self._resolved

    def __call__(self, *args: Any, **kwargs: Any) -> Any:
        return self._get()(*args, **kwargs)

    def __getattr__(self, name: str) -> Any:
        return getattr(self._get(), name)

    def __copy__(self) -> LazySymbol:
        return self

    def __deepcopy__(self, _memo: Any) -> LazySymbol:
        return self
