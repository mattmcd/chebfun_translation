"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/legpoly.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
leg2cheb = LazySymbol('chebfun_target.translated.leg2cheb', 'leg2cheb')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def legpoly(n: Any = _UNSET, dom: Any = _UNSET, normalize: Any = _UNSET, method: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (n, dom, normalize, method) if _a is not _UNSET])
    p = ml.ml_empty()
    C = ml.ml_empty()
    P = ml.ml_empty()
    c_leg = ml.ml_empty()
    pref = ml.ml_empty()
    methodIsSet = ml.false
    if ml.ml_bool(ml.isempty(n)):
        p = chebfun()
        return p
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(dom)))):
        dom = ml.ml_horzcat(ml.ml_neg(1), 1)
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(normalize)))):
        normalize = 0
    if ml.ml_bool(ml.ischar(dom)):
        if ml.ml_bool(ml.ml_eq(_nargin, 3)):
            method = normalize
            if ml.ml_bool(ml.ml_not(ml.isempty(method))):
                methodIsSet = ml.true
        normalize = dom
        dom = ml.ml_horzcat(ml.ml_neg(1), 1)
    if ml.ml_bool(ml.strncmp(normalize, 'norm', 4)):
        normalize = 1
    elif ml.ml_bool(ml.ischar(normalize)):
        normalize = 0
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 4)) and ml.ml_bool(ml.ml_not(ml.isempty(method))))):
        methodIsSet = ml.true
    if ml.ml_bool(ml.any(ml.isinf(dom))):
        ml.error('CHEBFUN:legpoly:infdomain', 'Legendre polynomials are not defined over an unbounded domain.')
    defaultPref = chebfunpref()
    pref = defaultPref
    tech = ml.feval(ml.ml_getfield(pref, 'tech'))
    if ml.ml_bool(ml.ml_not(ml.isa(tech, 'chebtech'))):
        pref = ml.ml_setfield(pref, 'tech', chebtech2)
    nMax = ml.max(n)
    nMax1 = ml.ml_add(nMax, 1)
    domIn = dom
    dom = ml.ml_get(dom, ml.ml_horzcat(1, ml.ml_end(dom, 0, 1)))
    if ml.ml_bool((ml.ml_bool(ml.ml_not(methodIsSet)) and ml.ml_bool(ml.ml_gt(nMax, 1000)))):
        method = 3
    elif ml.ml_bool(ml.ml_not(methodIsSet)):
        method = 2
    if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(methodIsSet)) and ml.ml_bool(ml.ml_eq(method, 3)))) and ml.ml_bool(ml.ml_lt(nMax, 5000)))) and ml.ml_bool(ml.ml_gt(ml.numel(n), ml.ml_mrdivide(nMax, 5))))):
        method = 1
    _switch_val = method
    if ml.ml_switch_match(_switch_val, 1):
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.unique, n)
        aa = _out_0
        bb = _out_1
        cc = _out_2
        P = ml.zeros(nMax1, ml.length(n))
        x = chebpts(nMax1, 2)
        L0 = ml.ones(nMax1, 1)
        L1 = x
        ind = 1
        for k in ml.ml_iter(ml.ml_colon(2, ml.ml_add(nMax, 2))):
            if ml.ml_bool(ml.ml_eq(ml.ml_get(aa, ind), ml.ml_sub(k, 2))):
                if ml.ml_bool(normalize):
                    invnrm = ml.sqrt(ml.ml_mrdivide(ml.ml_sub(ml.ml_mtimes(2, k), 3), ml.diff(dom)))
                    P = ml.ml_set_cow(P, ml.ml_mtimes(L0, invnrm), ml.ML_COLON, ind)
                else:
                    P = ml.ml_set_cow(P, L0, ml.ML_COLON, ind)
                ind = ml.ml_add(ind, 1)
            tmp = L1
            L1 = ml.ml_sub(ml.ml_times(ml.ml_mtimes(ml.ml_sub(2, ml.ml_mrdivide(1, k)), x), L1), ml.ml_mtimes(ml.ml_sub(1, ml.ml_mrdivide(1, k)), L0))
            L0 = tmp
        C = chebtech2.vals2coeffs(ml.ml_get(P, ml.ML_COLON, cc))
    elif ml.ml_switch_match(_switch_val, 2):
        pts = ml.ml_mtimes(2, nMax1)
        _out_0, _out_1 = ml.ml_call_nargout(2, chebpts, pts, 2)
        ignored = _out_0
        w = _out_1
        theta = ml.ml_mrdivide(ml.ml_mtimes(ml.pi, ml.ml_ctranspose(ml.ml_colon(ml.ml_sub(pts, 1), 0, ml.ml_neg(1)))), ml.ml_sub(pts, 1))
        A = ml.cos(ml.ml_mtimes(theta, ml.ml_colon(0, nMax)))
        D = ml.spdiags(ml.sqrt(ml.ml_get(w, ml.ML_COLON)), 0, pts, pts)
        Dinv = ml.spdiags(ml.ml_rdivide(1, ml.sqrt(ml.ml_get(w, ml.ML_COLON))), 0, pts, pts)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_mtimes(D, A), 0)
        Q = _out_0
        ignored = _out_1
        P = ml.ml_mtimes(Dinv, Q)
        if ml.ml_bool(normalize):
            PP = ml.ml_mtimes(ml.ml_get(P, ml.ML_COLON, ml.ml_add(n, 1)), ml.diag(ml.ml_mtimes(ml.sqrt(ml.ml_mrdivide(2, ml.diff(dom))), ml.sign(ml.ml_get(P, ml.ml_end(P, 0, 2), ml.ml_add(n, 1))))))
        else:
            PP = ml.ml_mtimes(ml.ml_get(P, ml.ML_COLON, ml.ml_add(n, 1)), ml.diag(ml.ml_rdivide(1, ml.ml_get(P, ml.ml_end(P, 0, 2), ml.ml_add(n, 1)))))
        C = chebtech2.vals2coeffs(PP)
        C = ml.ml_set_cow(C, ml.ml_empty(), ml.ml_colon(ml.ml_add(nMax1, 1), ml.ml_end(C, 0, 2)), ml.ML_COLON)
    elif ml.ml_switch_match(_switch_val, 3):
        c_leg = ml.zeros(ml.ml_add(nMax, 1), ml.numel(n))
        c_leg = ml.ml_set_cow(c_leg, ml.eye(ml.numel(n)), ml.ml_add(n, 1), ml.ML_COLON)
        if ml.ml_bool(normalize):
            C = leg2cheb(c_leg, 'norm')
        else:
            C = leg2cheb(c_leg)
    p = chebfun(C, dom, pref, 'coeffs')
    if ml.ml_bool(ml.ml_gt(ml.numel(domIn), 2)):
        p = ml.ml_dispatch('restrict', p, domIn)
    if ml.ml_bool(ml.ml_gt(ml.size(n, 1), 1)):
        p = ml.ml_transpose(p)
    return p
