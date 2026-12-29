"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/norm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def norm(F: Any = _UNSET) -> Any:
    v = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        v = ml.ml_empty()
        return v
    v = 0
    for jj in ml.ml_iter(ml.ml_colon(1, 3)):
        v = ml.ml_add(v, ml.sum(ml.ml_power(ml.norm(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), 2), 2)))
    v = ml.sqrt(v)
    return v
