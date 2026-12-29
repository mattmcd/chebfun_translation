"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def plus(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    X = ml.ml_empty()
    fIsBallfun = ml.isa(f, 'ballfun')
    gIsBallfun = ml.isa(g, 'ballfun')
    if ml.ml_bool(ml.isempty(f)):
        h = g
        if ml.ml_bool(ml.ml_not(gIsBallfun)):
            h = ballfun(h)
        return h
    if ml.ml_bool(ml.isempty(g)):
        h = f
        if ml.ml_bool(ml.ml_not(fIsBallfun)):
            h = ballfun(h)
        return h
    if ml.ml_bool((ml.ml_bool(fIsBallfun) and ml.ml_bool(gIsBallfun))):
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, f)
        mf = _out_0
        nf = _out_1
        pf = _out_2
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, g)
        mg = _out_0
        ng = _out_1
        pg = _out_2
        m = ml.max(mf, mg)
        n = ml.max(nf, ng)
        p = ml.max(pf, pg)
        X = ml.zeros(m, n, p)
        X = ml.ml_set_cow(X, ml.ml_getfield(f, 'coeffs'), ml.ml_colon(1, mf), ml.ml_colon(ml.ml_sub(ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1), ml.floor(ml.ml_mrdivide(nf, 2))), ml.ml_sub(ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), nf), ml.floor(ml.ml_mrdivide(nf, 2)))), ml.ml_colon(ml.ml_sub(ml.ml_add(ml.floor(ml.ml_mrdivide(p, 2)), 1), ml.floor(ml.ml_mrdivide(pf, 2))), ml.ml_sub(ml.ml_add(ml.floor(ml.ml_mrdivide(p, 2)), pf), ml.floor(ml.ml_mrdivide(pf, 2)))))
        X = ml.ml_set_cow(X, ml.ml_add(ml.ml_get(X, ml.ml_colon(1, mg), ml.ml_colon(ml.ml_sub(ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1), ml.floor(ml.ml_mrdivide(ng, 2))), ml.ml_sub(ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), ng), ml.floor(ml.ml_mrdivide(ng, 2)))), ml.ml_colon(ml.ml_sub(ml.ml_add(ml.floor(ml.ml_mrdivide(p, 2)), 1), ml.floor(ml.ml_mrdivide(pg, 2))), ml.ml_sub(ml.ml_add(ml.floor(ml.ml_mrdivide(p, 2)), pg), ml.floor(ml.ml_mrdivide(pg, 2))))), ml.ml_getfield(g, 'coeffs')), ml.ml_colon(1, mg), ml.ml_colon(ml.ml_sub(ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1), ml.floor(ml.ml_mrdivide(ng, 2))), ml.ml_sub(ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), ng), ml.floor(ml.ml_mrdivide(ng, 2)))), ml.ml_colon(ml.ml_sub(ml.ml_add(ml.floor(ml.ml_mrdivide(p, 2)), 1), ml.floor(ml.ml_mrdivide(pg, 2))), ml.ml_sub(ml.ml_add(ml.floor(ml.ml_mrdivide(p, 2)), pg), ml.floor(ml.ml_mrdivide(pg, 2)))))
        h = ballfun(X, 'coeffs')
    elif ml.ml_bool((ml.ml_bool(fIsBallfun) and ml.ml_bool(ml.isnumeric(g)))):
        S = ml.size(f)
        X = ml.ml_getfield(f, 'coeffs')
        X = ml.ml_set_cow(X, ml.ml_add(ml.ml_get(X, 1, ml.ml_add(ml.floor(ml.ml_mrdivide(ml.ml_get(S, 2), 2)), 1), ml.ml_add(ml.floor(ml.ml_mrdivide(ml.ml_get(S, 3), 2)), 1)), g), 1, ml.ml_add(ml.floor(ml.ml_mrdivide(ml.ml_get(S, 2), 2)), 1), ml.ml_add(ml.floor(ml.ml_mrdivide(ml.ml_get(S, 3), 2)), 1))
        h = ballfun(X, 'coeffs')
    elif ml.ml_bool((ml.ml_bool(ml.isnumeric(f)) and ml.ml_bool(gIsBallfun))):
        S = ml.size(g)
        X = ml.ml_getfield(g, 'coeffs')
        X = ml.ml_set_cow(X, ml.ml_add(ml.ml_get(X, 1, ml.ml_add(ml.floor(ml.ml_mrdivide(ml.ml_get(S, 2), 2)), 1), ml.ml_add(ml.floor(ml.ml_mrdivide(ml.ml_get(S, 3), 2)), 1)), f), 1, ml.ml_add(ml.floor(ml.ml_mrdivide(ml.ml_get(S, 2), 2)), 1), ml.ml_add(ml.floor(ml.ml_mrdivide(ml.ml_get(S, 3), 2)), 1))
        h = ballfun(X, 'coeffs')
    else:
        ml.error('BALLFUN:plus:unknown', ml.ml_horzcat("Undefined function 'plus' for input arguments of type ", '%s and %s.'), ml.class_(f), ml.class_(g))
    return h
