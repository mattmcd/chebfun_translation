"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/vertcat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vertcat(*_varargin: Any) -> Any:
    _nargin = 0 + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    F = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        F = ml.ml_cell_get(varargin, 1)
    elif ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 1)) and ml.ml_bool(ml.ml_le(_nargin, 3)))):
        if ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 2), 'chebfun3v')):
            f = ml.ml_cell_get(varargin, 1)
            F = ml.ml_cell_get(varargin, 2)
            if ml.ml_bool(ml.ml_gt(ml.ml_getfield(F, 'nComponents'), 2)):
                ml.error('CHEBFUN:CHEBFUN3:vertcat:tooManyComponents', 'Only CHEBFUN3V objects with 2 or 3 components are valid.')
            else:
                Fc = ml.ml_getfield(F, 'components')
                g = ml.ml_cell_get(Fc, 1)
                h = ml.ml_cell_get(Fc, 2)
                F = chebfun3v(ml.ml_cell((f, g, h)))
        elif ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 2), 'chebfun3')):
            F = chebfun3v(*(varargin[0] if varargin else ()))
        else:
            ml.error('CHEBFUN:CHEBFUN3:vertcat:badInputs', 'Inputs must be either CHEBFUN3 or CHEBFUN3V objects.')
    else:
        ml.error('CHEBFUN:CHEBFUN3:vertcat:tooManyInputs', 'Cannot vertically concatenate more than three objects.')
    return F
