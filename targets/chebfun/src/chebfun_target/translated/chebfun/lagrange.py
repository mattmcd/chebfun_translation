"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/lagrange.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def lagrange(x: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (x,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    f = ml.ml_empty()
    n = ml.length(x)
    if ml.ml_bool(ml.ml_eq(n, 0)):
        f = chebfun()
        return f
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(n, 1)) and ml.ml_bool(ml.ml_lt(_nargin, 2)))):
        ml.error('CHEBFUN:CHEBFUN:lagrange:nodomain', 'Domain must be specified when X is a scalar.')
    if ml.ml_bool(ml.ml_ne(ml.length(ml.unique(x)), n)):
        ml.error('CHEBFUN:CHEBFUN:lagrange:nonunique', 'Interpolation points must be unique.')
    y = ml.eye(n)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, x)
    x = _out_0
    idx = _out_1
    y = ml.ml_get(y, ml.ML_COLON, idx)
    f = chebfun.interp1(x, y, 'poly', *(varargin[0] if varargin else ()))
    return f
