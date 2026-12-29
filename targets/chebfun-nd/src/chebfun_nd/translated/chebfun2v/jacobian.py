"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/jacobian.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def jacobian(F: Any = _UNSET) -> Any:
    J = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        J = ml.ml_empty()
        return J
    if ml.ml_bool(ml.ml_eq(ml.ml_getfield(F, 'nComponents'), 3)):
        ml.error('CHEBFUN:CHEBFUN2V:jacobian:notSquare', 'Jacobian matrix is not square.')
    Fx = ml.diff(F, 1, 2)
    Fy = ml.diff(F, 1, 1)
    Fxc = ml.ml_getfield(Fx, 'components')
    Fyc = ml.ml_getfield(Fy, 'components')
    J = ml.ml_sub(ml.ml_times(ml.ml_cell_get(Fxc, 1), ml.ml_cell_get(Fyc, 2)), ml.ml_times(ml.ml_cell_get(Fyc, 1), ml.ml_cell_get(Fxc, 2)))
    return J
