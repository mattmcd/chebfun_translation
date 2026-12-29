"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/divgrad.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def divgrad(F: Any = _UNSET) -> Any:
    G = ml.ml_empty()
    nComponents = ml.ml_getfield(F, 'nComponents')
    if ml.ml_bool(ml.ml_gt(nComponents, 2)):
        ml.error('CHEBFUN:CHEBFUN2V:divgrad:components', 'Command is not defined for CHEBFUN2V objects with >2 components.')
    Fc = ml.ml_getfield(F, 'components')
    G = ml.ml_add(ml.diff(ml.ml_cell_get(Fc, 1), ml.ml_horzcat(2, 0)), ml.diff(ml.ml_cell_get(Fc, 2), ml.ml_horzcat(0, 2)))
    return G
