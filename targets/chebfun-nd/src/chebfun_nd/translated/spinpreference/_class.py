"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinpreference/spinpreference.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class spinpreference(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.dataplot = ml.ml_empty()
        obj.dealias = ml.ml_empty()
        obj.iterplot = ml.ml_empty()
        obj.Nplot = ml.ml_empty()
        obj.plot = ml.ml_empty()
        obj.scheme = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return obj

# --- Bound standalone @ClassName/*.m methods ---
