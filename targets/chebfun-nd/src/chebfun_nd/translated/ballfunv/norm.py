"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/norm.m via matlab-backends (NumPy)."""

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
    n1 = ml.ml_mpower(ml.abs(ml.norm(ml.ml_cell_get(ml.ml_getfield(F, 'comp', False), 1))), 2)
    n2 = ml.ml_mpower(ml.abs(ml.norm(ml.ml_cell_get(ml.ml_getfield(F, 'comp', False), 2))), 2)
    n3 = ml.ml_mpower(ml.abs(ml.norm(ml.ml_cell_get(ml.ml_getfield(F, 'comp', False), 3))), 2)
    v = ml.sqrt(ml.sum(ml.ml_horzcat(n1, n2, n3)))
    return v
