"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/checkBC.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def checkBC(N: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        bctype = ml.ml_empty()
        g = ml.ml_empty()
        bctype = 0
        g = chebfun2()
        dom = ml.ml_getfield(N, 'domain')
        _out_0, _out_1 = ml.ml_call_nargout(2, getBC, ml.ml_getfield(N, 'lbc'), ml.ml_get(dom, ml.ml_colon(3, 4)))
        ltype = _out_0
        lbc = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, getBC, ml.ml_getfield(N, 'rbc'), ml.ml_get(dom, ml.ml_colon(3, 4)))
        rtype = _out_0
        rbc = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, getBC, ml.ml_getfield(N, 'dbc'), ml.ml_get(dom, ml.ml_colon(1, 2)))
        dtype = _out_0
        dbc = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, getBC, ml.ml_getfield(N, 'ubc'), ml.ml_get(dom, ml.ml_colon(1, 2)))
        utype = _out_0
        ubc = _out_1
        if ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(ml.ml_horzcat(ltype, rtype, dtype, utype), 1))) and ml.ml_bool(checkCorners(lbc, rbc, dbc, ubc, dom)))):
            bctype = 1
            g = interpBC(lbc, rbc, dbc, ubc, m, n, dom)
        return ml.ml_return_n(_nargout, bctype, g)

def getBC(bc: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        bctype = ml.ml_empty()
        bcfun = ml.ml_empty()
        bctype = 0
        bcfun = 0
        if ml.ml_bool(ml.ml_not(ml.isempty(bc))):
            if ml.ml_bool(ml.isa(bc, 'chebfun')):
                bctype = 1
                bcfun = bc
            elif ml.ml_bool(ml.isa(bc, 'function_handle')):
                if ml.ml_bool(ml.ml_eq(ml.nargin(bc), 2)):
                    x = chebfun(ml.ml_anon((lambda x: x), '@(x)x'), dom)
                    f = ml.ml_get(bc, x, ml.ml_mtimes(0, x))
                    if ml.ml_bool(ml.isa(f, 'chebfun')):
                        L = ml.ml_dispatch('linearize', chebop(bc, dom), ml.ml_empty(), ml.ml_empty(), 0, 0)
                        if ml.ml_bool(ml.ml_eq(ml.ml_getfield(L, 'diffOrder'), 0)):
                            p = chebop2.recoverCoeffs(L)
                            if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.size(p, 1), 1)) and ml.ml_bool(ml.ml_eq(ml.size(p, 2), 1)))):
                                bctype = 1
                                bcfun = ml.ml_rdivide(ml.ml_neg(f), ml.ml_cell_get(p, 1))
        return ml.ml_return_n(_nargout, bctype, bcfun)

def checkCorners(lbc: Any = _UNSET, rbc: Any = _UNSET, dbc: Any = _UNSET, ubc: Any = _UNSET, dom: Any = _UNSET) -> Any:
    match = ml.ml_empty()
    pref = chebfunpref()
    tol = ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps')
    match = ml.ml_add(ml.ml_add(ml.ml_add(ml.abs(ml.ml_sub(ml.ml_get(lbc, ml.ml_get(dom, 3)), ml.ml_get(dbc, ml.ml_get(dom, 1)))), ml.abs(ml.ml_sub(ml.ml_get(lbc, ml.ml_get(dom, 4)), ml.ml_get(ubc, ml.ml_get(dom, 1))))), ml.abs(ml.ml_sub(ml.ml_get(rbc, ml.ml_get(dom, 3)), ml.ml_get(dbc, ml.ml_get(dom, 2))))), ml.abs(ml.ml_sub(ml.ml_get(rbc, ml.ml_get(dom, 4)), ml.ml_get(ubc, ml.ml_get(dom, 2)))))
    match = ml.ml_lt(match, ml.ml_mtimes(100, ml.sqrt(tol)))
    return match

def interpBC(lbc: Any = _UNSET, rbc: Any = _UNSET, dbc: Any = _UNSET, ubc: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, dom: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    G = ml.ml_empty()
    lbc_cfs = ml.chebcoeffs(lbc, m)
    rbc_cfs = ml.chebcoeffs(rbc, m)
    dbc_cfs = ml.chebcoeffs(dbc, n)
    ubc_cfs = ml.chebcoeffs(ubc, n)
    G = ml.zeros(m, n)
    G = ml.ml_set_cow(G, ml.ml_mrdivide(ml.ml_add(ubc_cfs, dbc_cfs), 2), 1, ml.ML_COLON)
    G = ml.ml_set_cow(G, ml.ml_mrdivide(ml.ml_sub(ubc_cfs, dbc_cfs), 2), 2, ml.ML_COLON)
    G = ml.ml_set_cow(G, ml.ml_sub(ml.ml_mrdivide(ml.ml_add(ml.ml_get(rbc_cfs, ml.ml_colon(1, 2)), ml.ml_get(lbc_cfs, ml.ml_colon(1, 2))), 2), ml.sum(ml.ml_get(G, ml.ml_colon(1, 2), ml.ml_colon(3, ml.ml_end(G, 1, 2), 2)), 2)), ml.ml_colon(1, 2), 1)
    G = ml.ml_set_cow(G, ml.ml_sub(ml.ml_mrdivide(ml.ml_sub(ml.ml_get(rbc_cfs, ml.ml_colon(1, 2)), ml.ml_get(lbc_cfs, ml.ml_colon(1, 2))), 2), ml.sum(ml.ml_get(G, ml.ml_colon(1, 2), ml.ml_colon(4, ml.ml_end(G, 1, 2), 2)), 2)), ml.ml_colon(1, 2), 2)
    G = ml.ml_set_cow(G, ml.ml_mrdivide(ml.ml_add(ml.ml_get(rbc_cfs, ml.ml_colon(3, ml.ml_end(rbc_cfs, 0, 1))), ml.ml_get(lbc_cfs, ml.ml_colon(3, ml.ml_end(lbc_cfs, 0, 1)))), 2), ml.ml_colon(3, ml.ml_end(G, 0, 2)), 1)
    G = ml.ml_set_cow(G, ml.ml_mrdivide(ml.ml_sub(ml.ml_get(rbc_cfs, ml.ml_colon(3, ml.ml_end(rbc_cfs, 0, 1))), ml.ml_get(lbc_cfs, ml.ml_colon(3, ml.ml_end(lbc_cfs, 0, 1)))), 2), ml.ml_colon(3, ml.ml_end(G, 0, 2)), 2)
    g = chebfun2(G, dom, 'coeffs')
    return g
