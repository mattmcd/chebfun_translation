"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/tangent.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def tangent(F: Any = _UNSET) -> Any:
    T = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        T = F
        return T
    T = ml.ml_sub(F, ml.ml_dispatch('normal', F))
    return T
