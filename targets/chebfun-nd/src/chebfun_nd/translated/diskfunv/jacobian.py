"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfunv/jacobian.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def jacobian(F: Any = _UNSET) -> Any:
    J = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        J = diskfun()
        return J
    Fx = ml.diff(F, 1)
    Fy = ml.diff(F, 2)
    Fxc = ml.ml_getfield(Fx, 'components')
    Fyc = ml.ml_getfield(Fy, 'components')
    J = ml.ml_sub(ml.ml_times(ml.ml_cell_get(Fxc, 1), ml.ml_cell_get(Fyc, 2)), ml.ml_times(ml.ml_cell_get(Fyc, 1), ml.ml_cell_get(Fxc, 2)))
    return J
