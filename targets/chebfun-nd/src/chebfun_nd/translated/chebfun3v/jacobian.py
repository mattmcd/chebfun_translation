"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3v/jacobian.m via matlab-backends (NumPy)."""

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
    if ml.ml_bool(ml.ml_ne(ml.ml_getfield(F, 'nComponents'), 3)):
        ml.error('CHEBFUN:CHEBFUN3V:jacobian:notSquare', 'Jacobian matrix is not square.')
    Fx = ml.diff(F, 1, 1)
    Fy = ml.diff(F, 1, 2)
    Fz = ml.diff(F, 1, 3)
    Fxc = ml.ml_getfield(Fx, 'components')
    Fyc = ml.ml_getfield(Fy, 'components')
    Fzc = ml.ml_getfield(Fz, 'components')
    J = ml.ml_add(ml.ml_sub(ml.ml_times(ml.ml_cell_get(Fxc, 1), ml.ml_sub(ml.ml_times(ml.ml_cell_get(Fyc, 2), ml.ml_cell_get(Fzc, 3)), ml.ml_times(ml.ml_cell_get(Fzc, 2), ml.ml_cell_get(Fyc, 3)))), ml.ml_times(ml.ml_cell_get(Fyc, 1), ml.ml_sub(ml.ml_times(ml.ml_cell_get(Fxc, 2), ml.ml_cell_get(Fzc, 3)), ml.ml_times(ml.ml_cell_get(Fzc, 2), ml.ml_cell_get(Fxc, 3))))), ml.ml_times(ml.ml_cell_get(Fzc, 1), ml.ml_sub(ml.ml_times(ml.ml_cell_get(Fxc, 2), ml.ml_cell_get(Fyc, 3)), ml.ml_times(ml.ml_cell_get(Fyc, 2), ml.ml_cell_get(Fxc, 3)))))
    return J
