"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/std.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def std(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    g = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        g = chebfun()
        return g
    dom = ml.ml_getfield(f, 'domain')
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        dim = 1
    elif ml.ml_bool(ml.ml_eq(_nargin, 3)):
        dim = ml.ml_cell_get(varargin, 2)
    else:
        ml.error('CHEBFUN:SEPARABLEAPPROX:std:nargin', 'Too many input arguments.')
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        mx = chebfun2((lambda f=f: ml.ml_anon((lambda x, y: ml.feval(ml.ml_transpose(ml.mean(f, 1)), x)), "@(x,y)feval(mean(f,1).',x)"))(), dom)
        g = ml.ml_transpose(ml.sqrt(ml.ml_mtimes(ml.ml_mrdivide(1, ml.diff(ml.ml_get(dom, ml.ml_colon(3, 4)))), ml.sum(ml.ml_power(ml.ml_sub(f, mx), 2), 1))))
    elif ml.ml_bool(ml.ml_eq(dim, 2)):
        my = chebfun2((lambda f=f: ml.ml_anon((lambda x, y: ml.feval(ml.mean(f, 2), y)), '@(x,y)feval(mean(f,2),y)'))(), dom)
        g = ml.sqrt(ml.ml_mtimes(ml.ml_mrdivide(1, ml.diff(ml.ml_get(dom, ml.ml_colon(1, 2)))), ml.sum(ml.ml_power(ml.ml_sub(f, my), 2), 2)))
    else:
        ml.error('CHEBFUN:SEPARABLEAPPROX:std:dim', 'Third argument should have value 1 or 2.')
    return g
