"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/poisson.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')
trigspec = LazySymbol('chebfun_target.translated.trigspec._class', 'trigspec')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def poisson(f: Any = _UNSET, const: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, const, m, n) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    u = ml.ml_empty()
    CFS = ml.ml_empty()
    F = ml.ml_empty()
    en = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 4)):
        n = m
    DF1m = trigspec.diffmat(m, 1, 1)
    DF2m = trigspec.diffmat(m, 2)
    DF2n = trigspec.diffmat(n, 2)
    cfs = trigtech(ml.ml_anon((lambda theta: ml.ml_times(ml.sin(ml.ml_mtimes(ml.pi, theta)), ml.cos(ml.ml_mtimes(ml.pi, theta)))), '@(theta)sin(pi*theta).*cos(pi*theta)'))
    Mcossin = trigspec.multmat(m, ml.ml_getfield(cfs, 'coeffs'))
    cfs = trigtech(ml.ml_anon((lambda theta: ml.ml_power(ml.sin(ml.ml_mtimes(ml.pi, theta)), 2)), '@(theta)sin(pi*theta).^2'))
    Msin2 = trigspec.multmat(m, ml.ml_getfield(cfs, 'coeffs'))
    Im = ml.speye(m)
    scl = ml.diag(DF2n)
    lam0 = trigpts(n, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
    th0 = trigpts(m, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
    if ml.ml_bool(ml.isa(f, 'function_handle')):
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, lam0, th0)
        rhs_lam = _out_0
        rhs_theta = _out_1
        F = ml.feval(f, rhs_lam, rhs_theta)
        tol = ml.ml_mtimes(ml.ml_mtimes(1e5, ml.max(ml.abs(ml.ml_get(F, ml.ML_COLON)))), ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
        F = trigtech.vals2coeffs(F)
        F = ml.ml_transpose(trigtech.vals2coeffs(ml.ml_transpose(F)))
    elif ml.ml_bool(ml.isa(f, 'spherefun')):
        tol = ml.ml_mtimes(ml.ml_mtimes(1e5, ml.ml_dispatch('vscale', f)), ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
        F = ml.ml_dispatch('coeffs2', f, n, m)
    elif ml.ml_bool(ml.isa(f, 'double')):
        tol = ml.ml_mtimes(1e5, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
        F = f
    k = ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1)
    floorm = ml.floor(ml.ml_mrdivide(m, 2))
    mm = ml.ml_colon(ml.ml_neg(floorm), ml.ml_sub(ml.ceil(ml.ml_mrdivide(m, 2)), 1))
    en = ml.ml_rdivide(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), ml.ml_add(1, ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), mm)))), ml.ml_sub(1, ml.ml_power(mm, 2)))
    en = ml.ml_set_cow(en, 0, ml.ml_horzcat(floorm, ml.ml_add(floorm, 2)))
    ii = ml.ml_colon(1, m)
    meanF = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_get(en, ii), ml.ml_get(F, ii, k)), ml.ml_get(en, ml.ml_add(ml.floor(ml.ml_mrdivide(m, 2)), 1)))
    if ml.ml_bool(ml.ml_gt(ml.abs(meanF), tol)):
        ml.warning('CHEBFUN:SPHEREFUN:POISSON:meanRHS', ml.ml_horzcat('The integral of the right hand side may not be zero, which is ', 'required for there to exist a solution to the Poisson ', 'equation. Subtracting the mean off the right hand side now.'))
    F = ml.ml_set_cow(F, ml.ml_sub(ml.ml_get(F, ml.ml_add(ml.floor(ml.ml_mrdivide(m, 2)), 1), k), meanF), ml.ml_add(ml.floor(ml.ml_mrdivide(m, 2)), 1), k)
    F = ml.ml_mtimes(Msin2, F)
    CFS = ml.zeros(m, n)
    L = ml.ml_add(ml.ml_mtimes(Msin2, DF2m), ml.ml_mtimes(Mcossin, DF1m))
    kk = ml.ml_horzcat(ml.ml_colon(ml.floor(ml.ml_mrdivide(n, 2)), 1, ml.ml_neg(1)), ml.ml_colon(ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 2), n))
    for k in ml.ml_iter(kk):
        CFS = ml.ml_set_cow(CFS, ml.ml_mldivide(ml.ml_add(L, ml.ml_mtimes(ml.ml_get(scl, k), Im)), ml.ml_get(F, ml.ML_COLON, k)), ml.ML_COLON, k)
    k = ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1)
    ii = ml.ml_horzcat(ml.ml_colon(1, floorm), ml.ml_colon(ml.ml_add(floorm, 2), m))
    CFS = ml.ml_set_cow(CFS, ml.ml_mldivide(ml.ml_vertcat(en, ml.ml_get(L, ii, ml.ML_COLON)), ml.ml_vertcat(0, ml.ml_get(F, ii, k))), ml.ML_COLON, k)
    u = ml.ml_add(spherefun.coeffs2spherefun(CFS), const)
    return u
