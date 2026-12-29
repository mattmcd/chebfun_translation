"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/integral2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def integral2(f: Any = _UNSET, c: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, c) if _a is not _UNSET])
    I = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        I = 0
        return I
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
    cols = _out_0
    D = _out_1
    rows = _out_2
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        I = ml.ml_mtimes(ml.ml_mtimes(ml.sum(cols), D), ml.ml_transpose(ml.sum(rows)))
    elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
        if ml.ml_bool(ml.isa(c, 'chebfun')):
            if ml.ml_bool(ml.ml_not(ml.isreal(c))):
                dom = ml.ml_getfield(f, 'domain')
                op = (lambda f=f: ml.ml_anon((lambda x, y: ml.sum(chebfun((lambda f=f, x=x, y=y: ml.ml_anon((lambda s: ml.ml_times(ml.feval(f, ml.ml_mtimes(s, x), ml.ml_mtimes(s, y)), s)), '@(s)feval(f,s*x,s*y).*s'))(), ml.ml_horzcat(0, 1)))), '@(x,y)sum(chebfun(@(s)feval(f,s*x,s*y).*s,[0 1]))'))()
                Fs = chebfun2(op, dom, 'vectorize')
                x = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'), dom)
                y = chebfun2(ml.ml_anon((lambda x, y: y), '@(x,y)y'), dom)
                F = ml.ml_vertcat(ml.ml_times(ml.ml_neg(Fs), y), ml.ml_times(Fs, x))
                I = ml.integral(F, c)
            else:
                ml.error('CHEBFUN:SEPARABLEAPPROX:integral2:input', 'Integration path must be complex-valued')
        elif ml.ml_bool(ml.isa(c, 'double')):
            restriction = c
            if ml.ml_bool(ml.ml_eq(ml.length(restriction), 4)):
                g = ml.ml_dispatch('restrict', f, restriction)
                if ml.ml_bool(ml.isa(g, 'separableApprox')):
                    I = ml.integral2(ml.ml_dispatch('restrict', f, restriction))
                elif ml.ml_bool(ml.isa(g, 'chebfun')):
                    I = ml.sum(ml.ml_dispatch('restrict', f, restriction))
            else:
                ml.error('CHEBFUN:SEPARABLEAPPROX:integral2:baddomain', 'Domain should have four corners.')
        else:
            ml.error('CHEBFUN:SEPARABLEAPPROX:integral2:nargin', 'Too many input arguments.')
    return I
