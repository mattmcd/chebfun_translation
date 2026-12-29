"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/diag.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diag(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    F = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        F = chebfun()
        return F
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        F = ml.feval(f, ml.ml_mrdivide(ml.pi, 4), ':', 'polar')
    else:
        c = ml.ml_cell_get(varargin, 1)
        if ml.ml_bool(ml.ml_ge(ml.abs(c), ml.pi)):
            ml.error('CHEBFUN:DISKFUN:diag:angleOutOfRange', 'Diagonal parameter must be between -pi and pi.')
        else:
            F = ml.feval(f, ml.ml_cell_get(varargin, 1), ':', 'polar')
    return F
