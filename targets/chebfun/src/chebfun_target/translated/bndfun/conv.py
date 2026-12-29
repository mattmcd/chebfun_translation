"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@bndfun/conv.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
cheb2leg = LazySymbol('chebfun_target.translated.cheb2leg', 'cheb2leg')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
leg2cheb = LazySymbol('chebfun_target.translated.leg2cheb', 'leg2cheb')
legpts = LazySymbol('chebfun_target.translated.legpts', 'legpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def conv(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    data = ml.ml_empty()
    domfk = ml.ml_empty()
    domgk = ml.ml_empty()
    y = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        h = bndfun()
        return h
    domF = ml.ml_getfield(f, 'domain')
    a = ml.ml_get(domF, 1)
    b = ml.ml_get(domF, 2)
    domG = ml.ml_getfield(g, 'domain')
    c = ml.ml_get(domG, 1)
    d = ml.ml_get(domG, 2)
    if ml.ml_bool(ml.ml_gt(ml.ml_sub(b, a), ml.ml_sub(d, c))):
        h = ml.conv(g, f)
        return h
    M = ml.length(f)
    N = ml.length(g)
    numPatches = ml.floor(ml.ml_mrdivide(ml.ml_sub(d, c), ml.ml_sub(b, a)))
    x = chebpts(N, ml.ml_horzcat(ml.ml_add(b, c), ml.ml_add(a, d)), 1)
    y = ml.ml_mtimes(0, x)
    map = (lambda x, a, b: ml.ml_sub(ml.ml_mrdivide(ml.ml_sub(x, a), ml.ml_sub(b, a)), ml.ml_mrdivide(ml.ml_sub(b, x), ml.ml_sub(b, a))))
    coeffsConvCost = ml.ml_mtimes(numPatches, ml.ml_mtimes(ml.ml_add(M, N), N))
    quadConvCost = ml.ml_mpower(ml.ml_add(M, N), 3)
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(numPatches, 1)) and ml.ml_bool(ml.ml_gt(coeffsConvCost, quadConvCost)))):
        h_left = ml.conv(f, ml.ml_dispatch('restrict', g, ml.ml_add(c, ml.ml_horzcat(0, ml.ml_sub(b, a)))))
        h_right = ml.conv(f, ml.ml_dispatch('restrict', g, ml.ml_sub(d, ml.ml_horzcat(ml.ml_sub(b, a), 0))))
        _out_0, _out_1 = ml.ml_call_nargout(2, legpts, ml.ceil(ml.ml_mrdivide(ml.ml_add(ml.ml_add(M, N), 5), 2)), ml.ml_horzcat(a, b))
        t = _out_0
        w = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, t, x)
        tt = _out_0
        xx = _out_1
        ft = ml.feval(f, t)
        gxmt = ml.feval(g, ml.ml_sub(xx, tt))
        y = ml.ml_mtimes(gxmt, ml.ml_times(ml.ml_ctranspose(w), ft))
        y = chebtech1.vals2coeffs(y)
        ay = ml.abs(y)
        my = ml.max(ay)
        loc = ml.max(ml.find(ml.ml_gt(ay, ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), my)), 1, 'last'), 1)
        if ml.ml_bool(ml.isempty(loc)):
            loc = 1
        y = ml.ml_get(y, ml.ml_colon(1, loc))
        data = ml.ml_setfield(data, 'domain', ml.ml_horzcat(ml.ml_add(b, c), ml.ml_add(a, d)))
        h_mid = bndfun(ml.ml_cell((ml.ml_empty(), y)), data)
        h = ml.ml_cell((ml.ml_cell_get(h_left, 1), h_mid, ml.ml_cell_get(h_right, ml.ml_end(h_right, 0, 1))))
        h = fixMaps(h)
        return h
    f_cheb = ml.get(f, 'coeffs')
    af = ml.abs(f_cheb)
    mf = ml.max(af)
    loc = ml.find(ml.ml_gt(af, ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), mf)), 1, 'last')
    if ml.ml_bool(ml.isempty(loc)):
        loc = 1
    f_cheb = ml.ml_get(f_cheb, ml.ml_colon(1, loc))
    f_leg = cheb2leg(f_cheb)
    doms = ml.ml_add(c, ml.ml_mtimes(ml.ml_sub(b, a), ml.ml_colon(0, numPatches)))
    g_restricted = ml.ml_dispatch('restrict', g, doms)
    doms = ml.ml_add(c, ml.ml_mtimes(ml.ml_sub(b, a), ml.ml_colon(0, numPatches)))
    if ml.ml_bool(ml.ml_not(ml.iscell(g_restricted))):
        g_restricted = ml.ml_cell((g_restricted,))
    for k in ml.ml_iter(ml.ml_colon(1, numPatches)):
        dk = ml.ml_get(doms, ml.ml_horzcat(k, ml.ml_add(k, 1)))
        dk_left = ml.ml_add(a, ml.ml_get(dk, 1))
        dk_mid = ml.ml_add(a, ml.ml_get(dk, 2))
        dk_right = ml.ml_add(b, ml.ml_get(dk, 2))
        gk = ml.ml_cell_get(g_restricted, k)
        gk = ml.ml_dispatch('simplify', gk)
        gk_leg = cheb2leg(ml.get(gk, 'coeffs'))
        _out_0, _out_1 = ml.ml_call_nargout(2, easyConv, f_leg, gk_leg)
        hLegL = _out_0
        hLegR = _out_1
        ind = ml.ml_and(ml.ml_le(dk_left, x), ml.ml_lt(x, dk_mid))
        if ml.ml_bool(ml.ml_eq(k, 1)):
            hLegL = leg2cheb(hLegL)
            data = ml.ml_setfield(data, 'domain', ml.ml_horzcat(dk_left, dk_mid))
            h_left = bndfun(ml.ml_cell((ml.ml_empty(), hLegL)), data)
        else:
            z = ml.ml_get(map, ml.ml_get(x, ind), dk_left, dk_mid)
            tmp = clenshawLegendre(z, hLegL)
            y = ml.ml_set_cow(y, ml.ml_add(ml.ml_get(y, ind), tmp), ind)
        if ml.ml_bool(ml.ml_lt(k, numPatches)):
            ind = ml.ml_and(ml.ml_le(dk_mid, x), ml.ml_lt(x, dk_right))
            z = ml.ml_get(map, ml.ml_get(x, ind), dk_mid, dk_right)
            tmp = clenshawLegendre(z, hLegR)
            y = ml.ml_set_cow(y, ml.ml_add(ml.ml_get(y, ind), tmp), ind)
    if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_sub(b, a), ml.ml_sub(d, c))), ml.ml_mtimes(10, ml.ml_eps(ml.norm(ml.ml_horzcat(a, b, c, d), ml.inf))))):
        hLegR = leg2cheb(hLegR)
        data = ml.ml_setfield(data, 'domain', ml.ml_add(d, ml.ml_horzcat(a, b)))
        h_right = bndfun(ml.ml_cell((ml.ml_empty(), hLegR)), data)
        h_mid = bndfun()
    else:
        finishLocation = ml.ml_add(ml.ml_add(a, c), ml.ml_mtimes(numPatches, ml.ml_sub(b, a)))
        gk = ml.ml_dispatch('restrict', g, ml.ml_sub(d, ml.ml_horzcat(ml.ml_sub(b, a), 0)))
        gk = ml.ml_dispatch('simplify', gk)
        gk_leg = cheb2leg(ml.get(gk, 'coeffs'))
        _out_0, _out_1 = ml.ml_call_nargout(2, easyConv, f_leg, gk_leg)
        hLegL = _out_0
        hLegR = _out_1
        hLegR = leg2cheb(hLegR)
        data = ml.ml_setfield(data, 'domain', ml.ml_horzcat(ml.ml_add(d, a), ml.ml_add(d, b)))
        h_right = bndfun(ml.ml_cell((ml.ml_empty(), hLegR)), data)
        remainderWidth = ml.ml_sub(ml.ml_add(d, a), finishLocation)
        domfk = ml.ml_add(b, ml.ml_horzcat(ml.ml_neg(remainderWidth), 0))
        domfk = ml.ml_set_cow(domfk, ml.max(ml.ml_get(domfk, 1), ml.ml_get(ml.ml_getfield(f, 'domain', False), 1)), 1)
        domfk = ml.ml_set_cow(domfk, ml.min(ml.ml_get(domfk, ml.ml_end(domfk, 0, 1)), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))), ml.ml_end(domfk, 0, 1))
        domgk = ml.ml_sub(ml.ml_horzcat(finishLocation, ml.ml_add(d, a)), b)
        domgk = ml.ml_set_cow(domgk, ml.max(ml.ml_get(domgk, 1), ml.ml_get(ml.ml_getfield(g, 'domain', False), 1)), 1)
        domgk = ml.ml_set_cow(domgk, ml.min(ml.ml_get(domgk, ml.ml_end(domgk, 0, 1)), ml.ml_get(ml.ml_getfield(g, 'domain', False), ml.ml_end(ml.ml_getfield(g, 'domain', False), 0, 1))), ml.ml_end(domgk, 0, 1))
        if ml.ml_bool(ml.ml_gt(ml.max(ml.diff(domfk), ml.diff(domgk)), ml.eps)):
            ind = ml.ml_le(finishLocation, x)
            z = ml.ml_get(map, ml.ml_get(x, ind), ml.ml_add(ml.ml_sub(d, b), ml.ml_mtimes(2, a)), ml.ml_add(d, a))
            tmp = clenshawLegendre(z, hLegL)
            y = ml.ml_set_cow(y, tmp, ind)
            fk = ml.ml_dispatch('restrict', f, domfk)
            fk = ml.ml_dispatch('simplify', fk)
            fk_leg = cheb2leg(ml.get(fk, 'coeffs'))
            gk = ml.ml_dispatch('restrict', g, domgk)
            gk = ml.ml_dispatch('simplify', gk)
            gk_leg = cheb2leg(ml.get(gk, 'coeffs'))
            _out_0, _out_1 = ml.ml_call_nargout(2, easyConv, fk_leg, gk_leg)
            hLegR = _out_1
            z = ml.ml_get(map, ml.ml_get(x, ind), finishLocation, ml.ml_add(d, a))
            tmp = clenshawLegendre(z, hLegR)
            y = ml.ml_set_cow(y, ml.ml_add(ml.ml_get(y, ind), ml.ml_mrdivide(ml.ml_mtimes(tmp, remainderWidth), ml.ml_sub(b, a))), ind)
        y = chebtech1.vals2coeffs(y)
        data = ml.ml_setfield(data, 'domain', ml.ml_horzcat(ml.ml_add(b, c), ml.ml_add(a, d)))
        h_mid = bndfun(ml.ml_cell((ml.ml_empty(), y)), data)
    if ml.ml_bool(ml.isempty(h_mid)):
        h = ml.ml_cell((ml.ml_mrdivide(ml.ml_mtimes(h_left, ml.ml_sub(b, a)), 2), ml.ml_mrdivide(ml.ml_mtimes(h_right, ml.ml_sub(b, a)), 2)))
    else:
        h = ml.ml_cell((ml.ml_mrdivide(ml.ml_mtimes(h_left, ml.ml_sub(b, a)), 2), ml.ml_mrdivide(ml.ml_mtimes(h_mid, ml.ml_sub(b, a)), 2), ml.ml_mrdivide(ml.ml_mtimes(h_right, ml.ml_sub(b, a)), 2)))
    h = fixMaps(h)
    return h

def fixMaps(h: Any = _UNSET) -> Any:
    if h is not _UNSET:
        h = ml.ml_copy(h)
    for n in ml.ml_iter(ml.ml_colon(2, ml.numel(h), 1)):
        end_left = ml.ml_get(ml.ml_getfield(ml.ml_cell_get(h, ml.ml_sub(n, 1)), 'domain', False), ml.ml_end(ml.ml_getfield(ml.ml_cell_get(h, ml.ml_sub(n, 1)), 'domain', False), 0, 1))
        end_right = ml.ml_get(ml.ml_getfield(ml.ml_cell_get(h, n), 'domain', False), 1)
        if ml.ml_bool(ml.ml_ne(end_left, end_right)):
            hs_left = ml.norm(ml.ml_getfield(ml.ml_cell_get(h, ml.ml_sub(n, 1)), 'domain'), ml.Inf)
            hs_right = ml.norm(ml.ml_getfield(ml.ml_cell_get(h, n), 'domain'), ml.Inf)
            if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(end_left, end_right)), ml.ml_mtimes(ml.ml_mtimes(2, ml.eps), ml.max(hs_left, hs_right)))):
                new_end = ml.ml_mrdivide(ml.ml_add(end_left, end_right), 2)
                h = ml.ml_cell_set(h, ml.ml_dispatch('changeMap', ml.ml_cell_get(h, ml.ml_sub(n, 1)), ml.ml_horzcat(ml.ml_get(ml.ml_getfield(ml.ml_cell_get(h, ml.ml_sub(n, 1)), 'domain', False), 1), new_end)), ml.ml_sub(n, 1))
                h = ml.ml_cell_set(h, ml.ml_dispatch('changeMap', ml.ml_cell_get(h, n), ml.ml_horzcat(new_end, ml.ml_get(ml.ml_getfield(ml.ml_cell_get(h, n), 'domain', False), ml.ml_end(ml.ml_getfield(ml.ml_cell_get(h, n), 'domain', False), 0, 1)))), n)
            else:
                ml.error('CHEBFUN:BNDFUN:conv:nonConsecutive', 'Pieces do not belong to consecutive subintervals.')
    return h

def easyConv(alpha: Any = _UNSET, beta: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        gammaL = ml.ml_empty()
        gammaR = ml.ml_empty()
        S = ml.ml_empty()
        def rec(S: Any = _UNSET, alpha: Any = _UNSET, beta: Any = _UNSET, sgn: Any = _UNSET) -> Any:
            gamma = ml.ml_empty()
            beta_scl = ml.ml_empty()
            scl = ml.ml_empty()
            vNew = ml.ml_empty()
            N = ml.length(beta)
            scl = ml.ml_rdivide(1, ml.ml_sub(ml.ml_mtimes(2, ml.ml_transpose(ml.ml_colon(1, N))), 1))
            scl = ml.ml_set_cow(scl, ml.ml_neg(ml.ml_get(scl, ml.ml_colon(2, ml.ml_end(scl, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(scl, 0, 1), 2))
            vNew = ml.ml_mtimes(S, alpha)
            v = vNew
            gamma = ml.ml_mtimes(ml.ml_get(beta, 1), vNew)
            beta_scl = ml.ml_times(scl, beta)
            beta_scl = ml.ml_set_cow(beta_scl, 0, 1)
            gamma = ml.ml_set_cow(gamma, ml.ml_add(ml.ml_get(gamma, 1), ml.ml_mtimes(ml.ml_transpose(ml.ml_get(vNew, ml.ml_colon(1, N))), beta_scl)), 1)
            if ml.ml_bool(ml.ml_eq(ml.length(beta), 1)):
                return gamma
            vNew = ml.ml_add(ml.ml_mtimes(S, v), ml.ml_mtimes(sgn, v))
            vOld = v
            v = vNew
            vNew = ml.ml_set_cow(vNew, 0, 1)
            gamma = ml.ml_add(gamma, ml.ml_mtimes(ml.ml_get(beta, 2), vNew))
            beta_scl = ml.ml_mtimes(ml.ml_neg(beta_scl), ml.ml_mrdivide(ml.ml_sub(2, 0.5), ml.ml_sub(2, 1.5)))
            beta_scl = ml.ml_set_cow(beta_scl, 0, 2)
            gamma = ml.ml_set_cow(gamma, ml.ml_add(ml.ml_get(gamma, 2), ml.ml_mtimes(ml.ml_transpose(ml.ml_get(vNew, ml.ml_colon(1, N))), beta_scl)), 2)
            for n in ml.ml_iter(ml.ml_colon(3, N)):
                vNew = ml.ml_add(ml.ml_mtimes(ml.ml_sub(ml.ml_mtimes(2, n), 3), ml.ml_mtimes(S, v)), vOld)
                vNew = ml.ml_set_cow(vNew, 0, ml.ml_colon(1, ml.ml_sub(n, 1)))
                gamma = ml.ml_add(gamma, ml.ml_mtimes(vNew, ml.ml_get(beta, n)))
                beta_scl = ml.ml_mtimes(ml.ml_neg(beta_scl), ml.ml_mrdivide(ml.ml_sub(n, 0.5), ml.ml_sub(n, 1.5)))
                beta_scl = ml.ml_set_cow(beta_scl, 0, n)
                gamma = ml.ml_set_cow(gamma, ml.ml_add(ml.ml_get(gamma, n), ml.ml_mtimes(ml.ml_transpose(ml.ml_get(vNew, ml.ml_colon(1, N))), beta_scl)), n)
                vOld = v
                v = vNew
            ag = ml.abs(gamma)
            mg = ml.max(ag)
            loc = ml.find(ml.ml_gt(ag, ml.ml_mtimes(ml.eps, mg)), 1, 'last')
            gamma = ml.ml_get(gamma, ml.ml_colon(1, loc))
            return gamma

        if ml.ml_bool(ml.ml_gt(ml.length(beta), ml.length(alpha))):
            tmp = alpha
            alpha = beta
            beta = tmp
        MN = ml.ml_add(ml.length(alpha), ml.length(beta))
        alpha = ml.ml_vertcat(alpha, ml.zeros(ml.ml_sub(MN, ml.length(alpha)), 1))
        e = ml.ml_horzcat(ml.ml_vertcat(1, ml.ml_rdivide(1, ml.ml_add(ml.ml_mtimes(2, ml.ml_transpose(ml.ml_colon(1, ml.ml_sub(MN, 1)))), 1))), ml.ml_vertcat(1, ml.zeros(ml.ml_sub(MN, 1), 1)), ml.ml_rdivide(ml.ml_neg(1), ml.ml_add(ml.ml_mtimes(2, ml.ml_transpose(ml.ml_colon(0, ml.ml_sub(MN, 1)))), 1)))
        S = ml.spdiags(e, ml.ml_colon(ml.ml_neg(1), 1), MN, MN)
        gammaL = rec(S, alpha, beta, ml.ml_neg(1))
        S = ml.ml_set_cow(S, ml.ml_neg(1), 1, 1)
        gammaR = rec(S, ml.ml_neg(alpha), beta, 1)
        return ml.ml_return_n(_nargout, gammaL, gammaR)

def clenshawLegendre(x: Any = _UNSET, alpha: Any = _UNSET) -> Any:
    val = ml.ml_empty()
    n = ml.length(alpha)
    b_old = 0
    b_cur = 0
    for k in ml.ml_iter(ml.ml_colon(ml.ml_sub(n, 1), 1, ml.ml_neg(1))):
        b_new = ml.ml_sub(ml.ml_add(ml.ml_get(alpha, ml.ml_add(k, 1)), ml.ml_times(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_add(ml.ml_mtimes(2, k), 1), ml.ml_add(k, 1)), x), b_cur)), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_add(k, 1), ml.ml_add(k, 2)), b_old))
        b_old = b_cur
        b_cur = b_new
    val = ml.ml_sub(ml.ml_add(ml.ml_get(alpha, 1), ml.ml_times(x, b_cur)), ml.ml_mtimes(0.5, b_old))
    return val
