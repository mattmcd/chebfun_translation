"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/vertcat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vertcat(*_varargin: Any) -> Any:
    _nargin = 0 + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    F = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        F = ml.ml_cell_get(varargin, 1)
    elif ml.ml_bool(ml.ml_eq(_nargin, 3)):
        if ml.ml_bool(ml.all(ml.cellfun(ml.ml_anon((lambda F: ml.isa(F, 'spherefun')), "@(F)isa(F,'spherefun')"), varargin))):
            F = spherefunv(*(varargin[0] if varargin else ()))
        else:
            ml.error('SPHEREFUN:vertcat:tooManyComponents', 'Only SPHEREFUN objects are valid to concatenate.')
    else:
        ml.error('SPHEREFUN:vertcat:tooManyInputs', 'Can only vertically concatenate three SPHEREFUN objects.')
    return F
