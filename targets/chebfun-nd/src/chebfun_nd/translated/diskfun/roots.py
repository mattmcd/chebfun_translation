"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/roots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
separableApprox = LazySymbol('chebfun_nd.translated.separableApprox._class', 'separableApprox')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def roots(*_varargin: Any) -> Any:
    _nargin = 0 + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    r = ml.ml_empty()
    if ml.ml_bool(ml.isempty(ml.ml_cell_get(varargin, 1))):
        r = ml.ml_empty()
        return r
    f = ml.ml_cell_get(varargin, 1)
    f = ml.cart2pol(f)
    if ml.ml_bool(ml.ml_gt(_nargin, 1)):
        if ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 2), 'diskfun')):
            g = ml.ml_cell_get(varargin, 2)
            dom = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, 0, 1)
            f = chebfun2((lambda f=f: ml.ml_anon((lambda t, r: ml.feval(f, t, r)), '@(t,r)feval(f,t,r)'))(), dom)
            g = chebfun2((lambda g=g: ml.ml_anon((lambda t, r: ml.feval(g, t, r, 'polar')), "@(t,r)feval(g,t,r,'polar')"))(), dom)
            r = separableApprox.roots(f, g, *ml.ml_as_csl(ml.ml_cell_get(varargin, ml.ml_colon(3, ml.ml_end(varargin, 0, 1)))))
            if ml.ml_bool(ml.ml_not(ml.isempty(r))):
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.pol2cart, ml.ml_get(r, ml.ML_COLON, 1), ml.ml_get(r, ml.ML_COLON, 2))
                x = _out_0
                y = _out_1
                r = ml.ml_horzcat(x, y)
            return r
    rts = separableApprox.roots(f, *ml.ml_as_csl(ml.ml_cell_get(varargin, ml.ml_colon(2, ml.ml_end(varargin, 0, 1)))))
    x = chebpts(ml.max(ml.length(rts), 101))
    r = ml.feval(rts, x)
    rvals = ml.ml_times(ml.imag(r), ml.exp(ml.ml_mtimes(1j, ml.real(r))))
    r = chebfun(rvals)
    return r
