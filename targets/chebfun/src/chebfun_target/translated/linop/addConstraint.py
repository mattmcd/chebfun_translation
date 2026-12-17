"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@linop/addConstraint.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
linopConstraint = LazySymbol('chebfun_target.translated.linopConstraint._class', 'linopConstraint')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def addConstraint(L: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    if L is not _UNSET:
        L = ml.ml_copy(L)
    if ml.ml_bool(ml.isequal(ml.ml_cell_get(varargin, 1), 'periodic')):
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(L, 'constraint')))):
            ml.warning('CHEBFUN:LINOP:addConstraint:overwrite', 'Clearing existing constraints to replace with periodicity.')
        L = ml.ml_dispatch('deriveContinuity', L, ml.ml_getfield(L, 'domain'), ml.true)
        L = ml.ml_setfield(L, 'constraint', ml.ml_getfield(L, 'continuity'))
        L = ml.ml_setfield(L, 'continuity', linopConstraint())
    else:
        L = ml.ml_setfield(L, 'constraint', ml.ml_dispatch('append', ml.ml_getfield(L, 'constraint'), *(varargin[0] if varargin else ())))
    return L
