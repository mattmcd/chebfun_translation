"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/randnfunsphere.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def randnfunsphere(lambda_: Any = _UNSET, type: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (lambda_, type) if _a is not _UNSET])
    f = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        lambda_ = 1
        type = 'white'
    elif ml.ml_bool(ml.ml_eq(_nargin, 1)):
        if ml.ml_bool(ml.isnumeric(lambda_)):
            type = 'white'
        elif ml.ml_bool((ml.ml_bool(ml.ischar(lambda_)) and ml.ml_bool(ml.strncmpi(lambda_, 'm', 1)))):
            lambda_ = 1
            type = 'monochromatic'
        else:
            ml.error('CHEBFUN:SPHEREFUN:randnspherefun:inputUnknown', "Input argument unknown, options are a positive number or the string 'monochromatic'.")
    elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
        if ml.ml_bool(ml.ml_not(ml.isnumeric(lambda_))):
            ml.error('CHEBFUN:SPHEREFUN:randnspherefun:inputUnknown', 'First input argument must be a positive number.')
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.ischar(type))) or ml.ml_bool(ml.ml_not(ml.strncmpi(type, 'm', 1))))):
            ml.error('CHEBFUN:SPHEREFUN:randnspherefun:inputUnknown', "Second input argument unknown.  The only option is 'monochromatic'.")
        else:
            type = 'monochromatic'
    deg = ml.floor(ml.ml_mrdivide(ml.ml_mtimes(2, ml.pi), lambda_))
    ll = trigpts(ml.ml_add(ml.ml_mtimes(2, deg), 2), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
    tt = ml.linspace(0, ml.pi, ml.ml_add(ml.ml_mtimes(2, deg), 2))
    if ml.ml_bool(ml.strcmpi(type, 'monochromatic')):
        c = ml.randn(ml.ml_add(ml.ml_mtimes(2, deg), 1), 1)
        c = ml.ml_mtimes(ml.sqrt(ml.ml_mrdivide(ml.ml_mtimes(4, ml.pi), ml.nnz(c))), c)
        f = spherefun(sphHarmSumFixedDeg(ll, tt, deg, c))
    else:
        c = ml.randn(ml.ml_mpower(ml.ml_add(deg, 1), 2), 1)
        c = ml.ml_mtimes(ml.sqrt(ml.ml_mrdivide(ml.ml_mtimes(4, ml.pi), ml.nnz(c))), c)
        f = spherefun(sphHarmSum(ll, tt, deg, c))
    f = ml.ml_dispatch('simplify', f)
    return f

def sphHarmSum(lam: Any = _UNSET, th: Any = _UNSET, deg: Any = _UNSET, coeffs: Any = _UNSET) -> Any:
    F = ml.ml_empty()
    costh = ml.ml_transpose(ml.cos(ml.ml_get(th, ml.ML_COLON)))
    lam = ml.ml_transpose(ml.ml_get(lam, ml.ML_COLON))
    c = ml.ml_get(coeffs, 1)
    coeffs = ml.ml_get(coeffs, ml.ml_colon(2, ml.ml_end(coeffs, 0, 1)))
    F = ml.ml_mtimes(ml.ml_mrdivide(1, ml.sqrt(ml.ml_mtimes(4, ml.pi))), c)
    for l in ml.ml_iter(ml.ml_colon(1, deg)):
        m = ml.ml_transpose(ml.ml_colon(0, l))
        a = ml.ml_rdivide(ml.ml_power(ml.ml_neg(1), m), ml.sqrt(ml.ml_mtimes(ml.ml_add(1, ml.double(ml.ml_eq(m, 0))), ml.pi)))
        G = ml.legendre(l, costh, 'norm')
        c = ml.ml_get(coeffs, ml.ml_colon(1, ml.ml_add(ml.ml_mtimes(2, l), 1)))
        coeffs = ml.ml_get(coeffs, ml.ml_colon(ml.ml_add(ml.ml_add(ml.ml_mtimes(2, l), 1), 1), ml.ml_end(coeffs, 0, 1)))
        Gp = ml.bsxfun(ml.ml_times, ml.ml_times(a, ml.ml_get(c, ml.ml_colon(ml.ml_add(l, 1), ml.ml_end(c, 0, 1)))), G)
        Gn = ml.bsxfun(ml.ml_times, ml.ml_times(ml.ml_get(a, ml.ml_colon(2, ml.ml_end(a, 0, 1))), ml.ml_get(c, ml.ml_colon(l, 1, ml.ml_neg(1)))), ml.ml_get(G, ml.ml_colon(2, ml.ml_end(G, 0, 3)), ml.ML_COLON, ml.ML_COLON))
        Gp = ml.permute(Gp, ml.ml_horzcat(2, 3, 1))
        Gn = ml.permute(Gn, ml.ml_horzcat(2, 3, 1))
        F = ml.ml_add(ml.ml_add(F, ml.sum(ml.bsxfun(ml.ml_mtimes, Gp, ml.permute(ml.cos(ml.ml_mtimes(ml.ml_ctranspose(ml.ml_colon(0, l)), lam)), ml.ml_horzcat(3, 2, 1))), 3)), ml.sum(ml.bsxfun(ml.ml_mtimes, Gn, ml.permute(ml.sin(ml.ml_mtimes(ml.ml_ctranspose(ml.ml_colon(1, l)), lam)), ml.ml_horzcat(3, 2, 1))), 3))
    return F

def sphHarmSumFixedDeg(lam: Any = _UNSET, th: Any = _UNSET, l: Any = _UNSET, c: Any = _UNSET) -> Any:
    F = ml.ml_empty()
    costh = ml.ml_transpose(ml.cos(ml.ml_get(th, ml.ML_COLON)))
    lam = ml.ml_transpose(ml.ml_get(lam, ml.ML_COLON))
    m = ml.ml_transpose(ml.ml_colon(0, l))
    a = ml.ml_rdivide(ml.ml_power(ml.ml_neg(1), m), ml.sqrt(ml.ml_mtimes(ml.ml_add(1, ml.double(ml.ml_eq(m, 0))), ml.pi)))
    F = ml.legendre(l, costh, 'norm')
    Fp = ml.bsxfun(ml.ml_times, ml.ml_times(a, ml.ml_get(c, ml.ml_colon(ml.ml_add(l, 1), ml.ml_end(c, 0, 1)))), F)
    Fn = ml.bsxfun(ml.ml_times, ml.ml_times(ml.ml_get(a, ml.ml_colon(2, ml.ml_end(a, 0, 1))), ml.ml_get(c, ml.ml_colon(l, 1, ml.ml_neg(1)))), ml.ml_get(F, ml.ml_colon(2, ml.ml_end(F, 0, 3)), ml.ML_COLON, ml.ML_COLON))
    Fp = ml.permute(Fp, ml.ml_horzcat(2, 3, 1))
    Fn = ml.permute(Fn, ml.ml_horzcat(2, 3, 1))
    F = ml.ml_add(ml.sum(ml.bsxfun(ml.ml_mtimes, Fp, ml.permute(ml.cos(ml.ml_mtimes(ml.ml_ctranspose(ml.ml_colon(0, l)), lam)), ml.ml_horzcat(3, 2, 1))), 3), ml.sum(ml.bsxfun(ml.ml_mtimes, Fn, ml.permute(ml.sin(ml.ml_mtimes(ml.ml_ctranspose(ml.ml_colon(1, l)), lam)), ml.ml_horzcat(3, 2, 1))), 3))
    return F
