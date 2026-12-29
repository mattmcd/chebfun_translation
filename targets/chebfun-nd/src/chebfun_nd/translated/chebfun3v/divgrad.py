"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3v/divgrad.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def divgrad(F: Any = _UNSET) -> Any:
    G = ml.ml_empty()
    nComponents = ml.ml_getfield(F, 'nComponents')
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(nComponents, 3)) or ml.ml_bool(ml.ml_gt(nComponents, 3)))):
        ml.error('CHEBFUN:CHEBFUN3V:divgrad:components', 'Defined only for CHEBFUN3V objects with three components.')
    Fc = ml.ml_getfield(F, 'components')
    G = ml.ml_add(ml.ml_add(ml.diff(ml.ml_cell_get(Fc, 1), 2, 1), ml.diff(ml.ml_cell_get(Fc, 2), 2, 2)), ml.diff(ml.ml_cell_get(Fc, 3), 2, 3))
    return G
