"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/poisson.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
cheb2leg = LazySymbol('chebfun_target.translated.cheb2leg', 'cheb2leg')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfun2eps = LazySymbol('chebfun_nd.translated.chebfun2eps', 'chebfun2eps')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')
leg2cheb = LazySymbol('chebfun_target.translated.leg2cheb', 'leg2cheb')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def poisson(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    u = ml.ml_empty()
    N = ml.ml_empty()
    dom = ml.ml_getfield(f, 'domain')
    scl_x = ml.ml_mpower(ml.ml_mrdivide(2, ml.ml_sub(ml.ml_get(dom, 2), ml.ml_get(dom, 1))), 2)
    scl_y = ml.ml_mpower(ml.ml_mrdivide(2, ml.ml_sub(ml.ml_get(dom, 4), ml.ml_get(dom, 3))), 2)
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        g = 0
        N = chebop2.setupLaplace(ml.ml_getfield(f, 'domain'))
        N = ml.ml_setfield(N, 'bc', g)
        u = ml.ml_mldivide(N, f)
        return u
    elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
        g = ml.ml_cell_get(varargin, 1)
        if ml.ml_bool(ml.ml_not(ml.isa(g, 'chebfun2'))):
            g = chebfun2(g, ml.ml_getfield(f, 'domain'))
        N = chebop2.setupLaplace(ml.ml_getfield(f, 'domain'))
        N = ml.ml_setfield(N, 'lbc', ml.feval(g, ml.ml_get(ml.ml_getfield(f, 'domain', False), 1), ':'))
        N = ml.ml_setfield(N, 'rbc', ml.feval(g, ml.ml_get(ml.ml_getfield(f, 'domain', False), 2), ':'))
        N = ml.ml_setfield(N, 'dbc', ml.feval(g, ':', ml.ml_get(ml.ml_getfield(f, 'domain', False), 3)))
        N = ml.ml_setfield(N, 'ubc', ml.feval(g, ':', ml.ml_get(ml.ml_getfield(f, 'domain', False), 4)))
        u = ml.ml_mldivide(N, f)
        return u
    g = ml.ml_cell_get(varargin, 1)
    m = ml.ml_cell_get(varargin, 2)
    method = ''
    if ml.ml_bool(ml.ml_eq(_nargin, 3)):
        n = m
    elif ml.ml_bool(ml.ml_eq(_nargin, 4)):
        if ml.ml_bool(ml.ischar(ml.ml_cell_get(varargin, 3))):
            method = ml.ml_cell_get(varargin, 3)
            n = m
        else:
            n = ml.ml_cell_get(varargin, 3)
    elif ml.ml_bool(ml.ml_eq(_nargin, 5)):
        n = ml.ml_cell_get(varargin, 3)
        method = ml.ml_cell_get(varargin, 4)
    else:
        ml.error('CHEBFUN2:POISSON:NARGIN', 'Too many input arguments to chebfun2.poisson().')
    tol = chebfun2eps()
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'coeffs2', f, m, n)
    Cf = _out_0
    Df = _out_1
    Rf = _out_2
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(g, 'double')) or ml.ml_bool(ml.isa(g, 'chebfun2')))) or ml.ml_bool(ml.isa(g, 'function_handle')))):
        if ml.ml_bool((ml.ml_bool(ml.isa(g, 'double')) or ml.ml_bool(ml.isa(g, 'function_handle')))):
            g = chebfun2(g, ml.ml_getfield(f, 'domain'))
        if ml.ml_bool(ml.ml_eq(ml.ml_getfield(g, 'domain'), ml.ml_getfield(f, 'domain'))):
            lapg = ml.ml_dispatch('lap', g)
            if ml.ml_bool(ml.ml_not(ml.ml_dispatch('iszero', lapg))):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'coeffs2', lapg, m, n)
                Cg = _out_0
                Dg = _out_1
                Rg = _out_2
                Cf = ml.ml_horzcat(Cf, Cg)
                Z = ml.zeros(ml.size(Df, 1), ml.size(Dg, 1))
                Df = ml.ml_vertcat(ml.ml_horzcat(Df, Z), ml.ml_horzcat(ml.ml_ctranspose(Z), ml.ml_neg(Dg)))
                Rf = ml.ml_horzcat(Rf, Rg)
        else:
            ml.error('CHEBFUN2:POISSON:BC', 'Dirichlet data should be on the same domain as F.')
    else:
        ml.error('CHEBFUN2:POISSON', 'Dirichlet data needs to be given as a scalar or function.')
    Cf = cheb2ultra(Cf)
    Rf = cheb2ultra(Rf)
    jj = ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(n, 1)))
    dsub = ml.ml_rdivide(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_times(ml.ml_times(ml.ml_rdivide(ml.ml_neg(1), ml.ml_mtimes(2, ml.ml_add(jj, ml.ml_mrdivide(3, 2)))), ml.ml_add(jj, 1)), ml.ml_add(jj, 2)), 1), 2), ml.ml_add(ml.ml_add(ml.ml_mrdivide(1, 2), jj), 2))
    dsup = ml.ml_rdivide(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_times(ml.ml_times(ml.ml_rdivide(ml.ml_neg(1), ml.ml_mtimes(2, ml.ml_add(jj, ml.ml_mrdivide(3, 2)))), ml.ml_add(jj, 1)), ml.ml_add(jj, 2)), 1), 2), ml.ml_add(ml.ml_mrdivide(1, 2), jj))
    d = ml.ml_sub(ml.ml_neg(dsub), dsup)
    Mn = ml.spdiags(ml.ml_horzcat(dsub, d, dsup), ml.ml_horzcat(ml.ml_neg(2), 0, 2), n, n)
    invDn = ml.spdiags(ml.ml_rdivide(ml.ml_neg(1), ml.ml_add(ml.ml_times(jj, ml.ml_add(jj, 3)), 2)), 0, n, n)
    Tn = ml.ml_mtimes(ml.ml_mtimes(scl_y, invDn), Mn)
    jj = ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(m, 1)))
    dsub = ml.ml_rdivide(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_times(ml.ml_times(ml.ml_rdivide(ml.ml_neg(1), ml.ml_mtimes(2, ml.ml_add(jj, ml.ml_mrdivide(3, 2)))), ml.ml_add(jj, 1)), ml.ml_add(jj, 2)), 1), 2), ml.ml_add(ml.ml_add(ml.ml_mrdivide(1, 2), jj), 2))
    dsup = ml.ml_rdivide(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_times(ml.ml_times(ml.ml_rdivide(ml.ml_neg(1), ml.ml_mtimes(2, ml.ml_add(jj, ml.ml_mrdivide(3, 2)))), ml.ml_add(jj, 1)), ml.ml_add(jj, 2)), 1), 2), ml.ml_add(ml.ml_mrdivide(1, 2), jj))
    d = ml.ml_sub(ml.ml_neg(dsub), dsup)
    Mm = ml.spdiags(ml.ml_horzcat(dsub, d, dsup), ml.ml_horzcat(ml.ml_neg(2), 0, 2), m, m)
    invDm = ml.spdiags(ml.ml_rdivide(ml.ml_neg(1), ml.ml_add(ml.ml_times(jj, ml.ml_add(jj, 3)), 2)), 0, m, m)
    Tm = ml.ml_mtimes(ml.ml_mtimes(scl_x, invDm), Mm)
    Cf = ml.ml_mtimes(invDm, Cf)
    Rf = ml.ml_mtimes(invDn, Rf)
    _switch_val = ml.lower(method)
    if ml.ml_switch_match(_switch_val, 'bartelsstewart'):
        X = chebop2.bartelsStewart(Tm, ml.eye(n), ml.eye(m), Tn, ml.ml_mtimes(ml.ml_mtimes(Cf, Df), ml.ml_transpose(Rf)), 0, 0)
        X = ml.ml_transpose(ultra1mx2cheb(ml.ml_transpose(ultra1mx2cheb(X))))
        u = chebfun2(X, ml.ml_getfield(f, 'domain'), 'coeffs')
    elif ml.ml_bool(ml.ml_eq(_switch_val, 'adi')) or ml.ml_bool(ml.ml_eq(_switch_val, 'fadi')) or ml.ml_bool(ml.ml_eq(_switch_val, '')):
        a = ml.ml_mtimes(ml.ml_mrdivide(ml.ml_neg(4), ml.ml_mpower(ml.pi, 2)), scl_y)
        b = ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(39), ml.ml_mpower(n, ml.ml_neg(4))), scl_y)
        c = ml.ml_mtimes(ml.ml_mtimes(39, ml.ml_mpower(m, ml.ml_neg(4))), scl_x)
        d = ml.ml_mtimes(ml.ml_mrdivide(4, ml.ml_mpower(ml.pi, 2)), scl_x)
        _out_0, _out_1 = ml.ml_call_nargout(2, chebop2.adiShifts, a, b, c, d, tol)
        p = _out_0
        q = _out_1
        if ml.ml_bool(ml.isempty(method)):
            rho = ml.size(Cf, 2)
            adi_test = ml.ml_lt(ml.min(m, n), ml.ml_mrdivide(ml.ml_mtimes(rho, ml.numel(p)), 2))
            if ml.ml_bool(adi_test):
                method = 'adi'
            else:
                method = 'fadi'
        if ml.ml_bool(ml.strcmpi(method, 'adi')):
            X = chebop2.adi(Tm, ml.ml_neg(ml.ml_ctranspose(Tn)), ml.ml_mtimes(ml.ml_mtimes(Cf, Df), ml.ml_transpose(Rf)), p, q)
            X = ml.ml_transpose(ultra1mx2cheb(ml.ml_transpose(ultra1mx2cheb(X))))
            u = chebfun2(X, ml.ml_getfield(f, 'domain'), 'coeffs')
        else:
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebop2.fadi, Tm, ml.ml_neg(Tn), ml.ml_mtimes(Cf, Df), Rf, p, q)
            UX = _out_0
            DX = _out_1
            VX = _out_2
            UX = ultra1mx2cheb(UX)
            VX = ultra1mx2cheb(VX)
            UX = chebfun(UX, ml.ml_get(dom, ml.ml_colon(3, 4)), 'coeffs')
            VX = chebfun(VX, ml.ml_get(dom, ml.ml_colon(1, 2)), 'coeffs')
            u = chebfun2()
            u = ml.ml_setfield(u, 'cols', UX)
            u = ml.ml_setfield(u, 'rows', VX)
            u = ml.ml_setfield(u, 'pivotValues', ml.ml_rdivide(1, ml.diag(DX)))
            u = ml.ml_setfield(u, 'domain', dom)
    else:
        ml.error('CHEBFUN2:POISSON:SOLVER', 'Method supplied to chebfun2.poisson() is not recognized.')
    u = ml.ml_add(u, g)
    return u

def cheb2ultra(X: Any = _UNSET) -> Any:
    m = ml.size(X, 1)
    if ml.ml_bool(ml.ml_le(m, 10000)):
        S = cheb2leg_mat(m)
        X = ml.ml_mtimes(S, X)
    else:
        X = cheb2leg(X)
    S = leg2ultra_mat(m)
    X = ml.ml_mtimes(S, X)
    return X

def ultra1mx2cheb(X: Any = _UNSET) -> Any:
    m = ml.size(X, 1)
    S = ultra1mx2leg_mat(m)
    X = ml.ml_mtimes(S, X)
    if ml.ml_bool(ml.ml_le(m, 10000)):
        S = leg2cheb_mat(m)
        X = ml.ml_mtimes(S, X)
    else:
        X = leg2cheb(X)
    return X

def leg2ultra_mat(n: Any = _UNSET) -> Any:
    S = ml.ml_empty()
    lam = ml.ml_mrdivide(1, 2)
    dg = ml.ml_rdivide(lam, ml.ml_ctranspose(ml.ml_add(lam, ml.ml_colon(2, ml.ml_sub(n, 1)))))
    v = ml.ml_vertcat(1, ml.ml_rdivide(lam, ml.ml_add(lam, 1)), dg)
    w = ml.ml_vertcat(0, 0, ml.ml_neg(dg))
    S = ml.spdiags(ml.ml_horzcat(v, w), ml.ml_horzcat(0, 2), n, n)
    return S

def ultra1mx2leg_mat(n: Any = _UNSET) -> Any:
    S = ml.ml_empty()
    d = ml.ones(n, 1)
    S = ml.spdiags(ml.ml_ctranspose(ml.ml_rdivide(ml.ml_rdivide(ml.ml_times(ml.ml_colon(1, n), ml.ml_colon(2, ml.ml_add(n, 1))), 2), ml.ml_colon(ml.ml_mrdivide(3, 2), ml.ml_add(n, ml.ml_mrdivide(1, 2))))), 0, n, n)
    S = ml.ml_mtimes(ml.spdiags(ml.ml_horzcat(d, ml.ml_neg(d)), ml.ml_horzcat(0, ml.ml_neg(2)), n, n), S)
    return S

def cheb2leg_mat(N: Any = _UNSET) -> Any:
    L = ml.ml_empty()
    vals = ml.ml_empty()
    vals = ml.zeros(ml.ml_mtimes(2, N), 1)
    vals = ml.ml_set_cow(vals, ml.sqrt(ml.pi), 1)
    vals = ml.ml_set_cow(vals, ml.ml_mrdivide(2, ml.ml_get(vals, 1)), 2)
    for i in ml.ml_iter(ml.ml_colon(2, ml.ml_mtimes(2, ml.ml_sub(N, 1)), 2)):
        vals = ml.ml_set_cow(vals, ml.ml_mtimes(ml.ml_get(vals, ml.ml_sub(i, 1)), ml.ml_sub(1, ml.ml_mrdivide(1, i))), ml.ml_add(i, 1))
        vals = ml.ml_set_cow(vals, ml.ml_mtimes(ml.ml_get(vals, i), ml.ml_sub(1, ml.ml_mrdivide(1, ml.ml_add(i, 1)))), ml.ml_add(i, 2))
    L = ml.zeros(N, N)
    for j in ml.ml_iter(ml.ml_colon(0, ml.ml_sub(N, 1))):
        for k in ml.ml_iter(ml.ml_colon(ml.ml_add(j, 2), ml.ml_sub(N, 1), 2)):
            L = ml.ml_set_cow(L, ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(k), ml.ml_add(j, 0.5)), ml.ml_rdivide(ml.ml_get(vals, ml.ml_add(ml.ml_sub(ml.ml_sub(k, j), 2), 1)), ml.ml_sub(k, j))), ml.ml_rdivide(ml.ml_get(vals, ml.ml_add(ml.ml_sub(ml.ml_add(k, j), 1), 1)), ml.ml_add(ml.ml_add(j, k), 1))), ml.ml_add(j, 1), ml.ml_add(k, 1))
    c = ml.ml_mrdivide(ml.sqrt(ml.pi), 2)
    for j in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(N, 1))):
        L = ml.ml_set_cow(L, ml.ml_rdivide(c, ml.ml_get(vals, ml.ml_add(ml.ml_mtimes(2, j), 1))), ml.ml_add(j, 1), ml.ml_add(j, 1))
    L = ml.ml_set_cow(L, 1, 1, 1)
    return L

def leg2cheb_mat(N: Any = _UNSET) -> Any:
    M = ml.ml_empty()
    vals = ml.ml_empty()
    vals = ml.zeros(ml.ml_mtimes(2, N), 1)
    vals = ml.ml_set_cow(vals, ml.sqrt(ml.pi), 1)
    vals = ml.ml_set_cow(vals, ml.ml_mrdivide(2, ml.ml_get(vals, 1)), 2)
    for i in ml.ml_iter(ml.ml_colon(2, ml.ml_mtimes(2, ml.ml_sub(N, 1)), 2)):
        vals = ml.ml_set_cow(vals, ml.ml_mtimes(ml.ml_get(vals, ml.ml_sub(i, 1)), ml.ml_sub(1, ml.ml_mrdivide(1, i))), ml.ml_add(i, 1))
        vals = ml.ml_set_cow(vals, ml.ml_mtimes(ml.ml_get(vals, i), ml.ml_sub(1, ml.ml_mrdivide(1, ml.ml_add(i, 1)))), ml.ml_add(i, 2))
    M = ml.zeros(N, N)
    for j in ml.ml_iter(ml.ml_colon(0, ml.ml_sub(N, 1))):
        for k in ml.ml_iter(ml.ml_colon(j, ml.ml_sub(N, 1), 2)):
            M = ml.ml_set_cow(M, ml.ml_times(ml.ml_mtimes(ml.ml_mrdivide(2, ml.pi), ml.ml_get(vals, ml.ml_add(ml.ml_sub(k, j), 1))), ml.ml_get(vals, ml.ml_add(ml.ml_add(k, j), 1))), ml.ml_add(j, 1), ml.ml_add(k, 1))
    M = ml.ml_set_cow(M, ml.ml_mtimes(0.5, ml.ml_get(M, 1, ml.ML_COLON)), 1, ml.ML_COLON)
    return M
