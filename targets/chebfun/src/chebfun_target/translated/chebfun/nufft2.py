"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/nufft2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def nufft2(c: Any = _UNSET, x: Any = _UNSET, y: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (c, x, y, tol) if _a is not _UNSET])
    f = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 4)):
        tol = ml.ml_mtimes(100, ml.eps)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, x)
    M = _out_0
    N = _out_1
    if ml.ml_bool(ml.ml_not(ml.all(ml.ml_eq(ml.size(y), ml.ml_horzcat(M, N))))):
        ml.error('CHEBFUN:CHEBFUN:nufft2:SampleArrays', 'The dimensions of X and Y are not the same.')
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, c)
    m = _out_0
    n = _out_1
    x = ml.ml_get(x, ml.ML_COLON)
    y = ml.ml_get(y, ml.ML_COLON)
    xj = ml.ml_mrdivide(ml.round(ml.ml_mtimes(n, x)), n)
    xt = ml.ml_add(ml.mod(ml.round(ml.ml_mtimes(n, x)), n), 1)
    yj = ml.ml_mrdivide(ml.round(ml.ml_mtimes(m, y)), m)
    yt = ml.ml_add(ml.mod(ml.round(ml.ml_mtimes(m, y)), m), 1)
    er = ml.ml_mtimes(m, ml.ml_sub(y, yj))
    gam = ml.norm(er, ml.inf)
    xi = ml.log(ml.ml_mrdivide(ml.ml_mrdivide(ml.log(ml.ml_mrdivide(10, tol)), gam), 7))
    lw = ml.ml_sub(ml.ml_add(ml.ml_add(ml.ml_sub(xi, ml.log(xi)), ml.ml_mrdivide(ml.log(xi), xi)), ml.ml_mrdivide(ml.ml_mtimes(0.5, ml.ml_mpower(ml.log(xi), 2)), ml.ml_mpower(xi, 2))), ml.ml_mrdivide(ml.log(xi), ml.ml_mpower(xi, 2)))
    K1 = ml.ceil(ml.ml_mtimes(ml.ml_mtimes(5, gam), ml.exp(lw)))
    scl = ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(1j), ml.pi), er))
    U1 = ml.ml_times(ml.repmat(scl, 1, K1), ml.ml_mtimes(chebT(ml.ml_sub(K1, 1), ml.ml_mrdivide(er, gam)), besselCoeffs(K1, gam)))
    V1 = chebT(ml.ml_sub(K1, 1), ml.ml_sub(ml.ml_mrdivide(ml.ml_mtimes(2, ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(m, 1)))), m), 1))
    er = ml.ml_mtimes(n, ml.ml_sub(x, xj))
    gam = ml.norm(er, ml.inf)
    xi = ml.log(ml.ml_mrdivide(ml.ml_mrdivide(ml.log(ml.ml_mrdivide(10, tol)), gam), 7))
    lw = ml.ml_sub(ml.ml_add(ml.ml_add(ml.ml_sub(xi, ml.log(xi)), ml.ml_mrdivide(ml.log(xi), xi)), ml.ml_mrdivide(ml.ml_mtimes(0.5, ml.ml_mpower(ml.log(xi), 2)), ml.ml_mpower(xi, 2))), ml.ml_mrdivide(ml.log(xi), ml.ml_mpower(xi, 2)))
    K2 = ml.ceil(ml.ml_mtimes(ml.ml_mtimes(5, gam), ml.exp(lw)))
    scl = ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(1j), ml.pi), er))
    U2 = ml.ml_times(ml.repmat(scl, 1, K2), ml.ml_mtimes(chebT(ml.ml_sub(K2, 1), ml.ml_mrdivide(er, gam)), besselCoeffs(K2, gam)))
    V2 = chebT(ml.ml_sub(K2, 1), ml.ml_sub(ml.ml_mrdivide(ml.ml_mtimes(2, ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(n, 1)))), n), 1))
    f = ml.zeros(ml.ml_mtimes(M, N), 1)
    for r in ml.ml_iter(ml.ml_colon(1, K2)):
        Ar = ml.ml_transpose(ml.fft(ml.bsxfun(ml.ml_times, ml.ml_transpose(c), ml.ml_get(V2, ml.ML_COLON, r))))
        for s in ml.ml_iter(ml.ml_colon(1, K1)):
            fj = ml.fft(ml.bsxfun(ml.ml_times, Ar, ml.ml_get(V1, ml.ML_COLON, s)))
            f = ml.ml_add(f, ml.ml_times(ml.ml_times(ml.ml_get(U1, ml.ML_COLON, s), ml.ml_get(fj, ml.ml_add(ml.ml_get(yt, ml.ML_COLON), ml.ml_mtimes(m, ml.ml_sub(ml.ml_get(xt, ml.ML_COLON), 1))))), ml.ml_get(U2, ml.ML_COLON, r)))
    f = ml.reshape(f, M, N)
    return f

def besselCoeffs(K: Any = _UNSET, gam: Any = _UNSET) -> Any:
    cfs = ml.ml_empty()
    arg = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_neg(gam), ml.pi), 2)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.ml_colon(0, ml.ml_sub(K, 1)))
    pp = _out_0
    qq = _out_1
    cfs = ml.ml_times(ml.ml_times(ml.ml_mtimes(4, ml.ml_power(1j, qq)), ml.besselj(ml.ml_mrdivide(ml.ml_add(pp, qq), 2), arg)), ml.besselj(ml.ml_mrdivide(ml.ml_sub(qq, pp), 2), arg))
    cfs = ml.ml_set_cow(cfs, 0, ml.ml_colon(2, ml.ml_end(cfs, 0, 2), 2), ml.ml_colon(1, ml.ml_end(cfs, 1, 2), 2))
    cfs = ml.ml_set_cow(cfs, 0, ml.ml_colon(1, ml.ml_end(cfs, 0, 2), 2), ml.ml_colon(2, ml.ml_end(cfs, 1, 2), 2))
    cfs = ml.ml_set_cow(cfs, ml.ml_mrdivide(ml.ml_get(cfs, 1, ml.ML_COLON), 2), 1, ml.ML_COLON)
    cfs = ml.ml_set_cow(cfs, ml.ml_mrdivide(ml.ml_get(cfs, ml.ML_COLON, 1), 2), ml.ML_COLON, 1)
    return cfs

def chebT(n: Any = _UNSET, x: Any = _UNSET) -> Any:
    T = ml.ml_empty()
    N = ml.size(x, 1)
    T = ml.zeros(N, ml.ml_add(n, 1))
    T = ml.ml_set_cow(T, 1, ml.ML_COLON, 1)
    if ml.ml_bool(ml.ml_eq(n, 0)):
        return T
    T = ml.ml_set_cow(T, x, ml.ML_COLON, 2)
    twoX = ml.ml_mtimes(2, x)
    for k in ml.ml_iter(ml.ml_colon(2, n)):
        T = ml.ml_set_cow(T, ml.ml_sub(ml.ml_times(twoX, ml.ml_get(T, ml.ML_COLON, k)), ml.ml_get(T, ml.ML_COLON, ml.ml_sub(k, 1))), ml.ML_COLON, ml.ml_add(k, 1))
    return T
