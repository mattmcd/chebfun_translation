"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/size.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def size(v: Any = _UNSET) -> Any:
    S = ml.ml_empty()
    if ml.ml_bool(ml.isempty(v)):
        S = ml.ml_empty()
        return S
    V = ml.ml_getfield(v, 'comp')
    S = ml.ml_vertcat(ml.size(ml.ml_cell_get(V, 1)), ml.size(ml.ml_cell_get(V, 2)), ml.size(ml.ml_cell_get(V, 3)))
    return S
