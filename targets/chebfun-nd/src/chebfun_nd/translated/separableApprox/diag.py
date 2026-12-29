"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/diag.m via matlab-backends (NumPy)."""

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
    if ml.ml_bool(ml.isempty(f)):
        f = chebfun()
        return f
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        c = 0
    else:
        c = ml.ml_cell_get(varargin, 1)
        if ml.ml_bool(ml.ml_not(ml.isa(c, 'double'))):
            ml.error('CHEBFUN:SEPARABLEAPPROX:diag:diag', 'Second argument to diag should be a double.')
    dom = ml.ml_getfield(f, 'domain')
    dom = ml.ml_horzcat(ml.max(ml.ml_get(dom, 1), ml.ml_sub(ml.ml_get(dom, 3), c)), ml.min(ml.ml_get(dom, 2), ml.ml_sub(ml.ml_get(dom, 4), c)))
    f = chebfun((lambda c=c, f=f: ml.ml_anon((lambda x: ml.feval(f, x, ml.ml_add(x, c))), '@(x)feval(f,x,x+c)'))(), dom)
    return f
