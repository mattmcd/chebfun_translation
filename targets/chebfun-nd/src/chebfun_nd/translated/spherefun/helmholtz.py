"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/helmholtz.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
trigspec = LazySymbol('chebfun_target.translated.trigspec._class', 'trigspec')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def helmholtz(f: Any = _UNSET, K: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, K, m, n) if _a is not _UNSET])
    u = ml.ml_empty()
    CFS = ml.ml_empty()
    en = ml.ml_empty()
    lam0 = ml.ml_empty()
    th0 = ml.ml_empty()
    c = 1
    if ml.ml_bool(ml.ml_lt(_nargin, 4)):
        n = m
    if ml.ml_bool(ml.ml_eq(K, 0)):
        u = spherefun.poisson(f, 0, m, n)
        return u
    e = ml.eig(ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(1), ml.ml_mpower(K, 2)), ml.ml_horzcat(1, 0)))
    e = ml.ml_get(e, ml.ml_gt(e, 0))
    e = ml.ml_get(e, ml.ml_lt(ml.abs(ml.ml_sub(e, ml.round(e))), 1e-13))
    if ml.ml_bool(ml.ml_not(ml.isempty(e))):
        ml.error('SPHEREFUN:HELMHOLTZ:EIGENVALUE', 'There are infinitely many solutions since K is an eigenvalue of the Helmholtz operator.')
    if ml.ml_bool((ml.ml_bool(ml.ml_le(m, 0)) or ml.ml_bool(ml.ml_le(n, 0)))):
        ml.error('CHEBFUN:SPHEREFUN:HELMHOLTZ:badInput', 'Discretization sizes should be positive numbers')
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(m, 1)) and ml.ml_bool(ml.ml_eq(n, 1)))):
        f = spherefun(f)
        u = ml.ml_add(ml.ml_mrdivide(ml.ml_dispatch('mean2', f), ml.ml_mpower(K, 2)), ml.ml_mtimes(0, f))
        return u
    m = ml.ml_add(m, ml.mod(m, 2))
    Im = ml.speye(m)
    DF1m = trigspec.diffmat(m, 1, 1)
    DF2m = trigspec.diffmat(m, 2)
    DF2n = trigspec.diffmat(n, 2)
    cfs = trigtech(ml.ml_anon((lambda theta: ml.ml_times(ml.sin(ml.ml_mtimes(ml.pi, theta)), ml.cos(ml.ml_mtimes(ml.pi, theta)))), '@(theta)sin(pi*theta).*cos(pi*theta)'))
    Mcossin = trigspec.multmat(m, ml.ml_getfield(cfs, 'coeffs'))
    cfs = trigtech(ml.ml_anon((lambda theta: ml.ml_power(ml.sin(ml.ml_mtimes(ml.pi, theta)), 2)), '@(theta)sin(pi*theta).^2'))
    Msin2 = trigspec.multmat(m, ml.ml_getfield(cfs, 'coeffs'))
    lam0 = ml.ml_ctranspose(ml.linspace(ml.ml_neg(ml.pi), ml.pi, ml.ml_add(n, 1)))
    lam0 = ml.ml_set_cow(lam0, ml.ml_empty(), ml.ml_end(lam0, 0, 1))
    th0 = ml.ml_ctranspose(ml.linspace(ml.ml_neg(ml.pi), ml.pi, ml.ml_add(m, 1)))
    th0 = ml.ml_set_cow(th0, ml.ml_empty(), ml.ml_end(th0, 0, 1))
    if ml.ml_bool(ml.isa(f, 'function_handle')):
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, lam0, th0)
        rhs_lam = _out_0
        rhs_th = _out_1
        F = ml.feval(f, rhs_lam, rhs_th)
        F = trigtech.vals2coeffs(F)
        F = ml.ml_transpose(trigtech.vals2coeffs(ml.ml_transpose(F)))
    elif ml.ml_bool(ml.isa(f, 'spherefun')):
        F = ml.ml_dispatch('coeffs2', f, n, m)
    k = ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1)
    floorm = ml.floor(ml.ml_mrdivide(m, 2))
    mm = ml.ml_colon(ml.ml_neg(floorm), ml.ml_sub(ml.ceil(ml.ml_mrdivide(m, 2)), 1))
    en = ml.ml_rdivide(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), ml.ml_add(1, ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), mm)))), ml.ml_sub(1, ml.ml_power(mm, 2)))
    en = ml.ml_set_cow(en, 0, ml.ml_horzcat(floorm, ml.ml_add(floorm, 2)))
    int_const = ml.ml_mrdivide(ml.ml_mtimes(en, ml.ml_get(F, ml.ML_COLON, k)), ml.ml_mpower(K, 2))
    F = ml.ml_mrdivide(ml.ml_mtimes(Msin2, F), ml.ml_mpower(K, 2))
    CFS = ml.zeros(m, n)
    L = ml.ml_add(ml.ml_mrdivide(ml.ml_mtimes(c, ml.ml_add(ml.ml_mtimes(Msin2, DF2m), ml.ml_mtimes(Mcossin, DF1m))), ml.ml_mpower(K, 2)), Msin2)
    scl = ml.ml_mrdivide(ml.ml_mtimes(c, ml.diag(DF2n)), ml.ml_mpower(K, 2))
    for k in ml.ml_iter(ml.ml_horzcat(ml.ml_colon(ml.floor(ml.ml_mrdivide(n, 2)), 1, ml.ml_neg(1)), ml.ml_colon(ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 2), n))):
        CFS = ml.ml_set_cow(CFS, ml.ml_mldivide(ml.ml_add(L, ml.ml_mtimes(ml.ml_get(scl, k), Im)), ml.ml_get(F, ml.ML_COLON, k)), ml.ML_COLON, k)
    k = ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1)
    ii = ml.ml_horzcat(ml.ml_colon(1, floorm), ml.ml_colon(ml.ml_add(floorm, 2), m))
    CFS = ml.ml_set_cow(CFS, ml.ml_mldivide(ml.ml_vertcat(en, ml.ml_get(L, ii, ml.ML_COLON)), ml.ml_vertcat(int_const, ml.ml_get(F, ii, k))), ml.ML_COLON, k)
    u = spherefun.coeffs2spherefun(CFS)
    return u
