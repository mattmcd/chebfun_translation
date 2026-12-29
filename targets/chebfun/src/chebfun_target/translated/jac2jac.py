"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/jac2jac.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def jac2jac(c_jac: Any = _UNSET, alpha: Any = _UNSET, beta: Any = _UNSET, gam: Any = _UNSET, delta: Any = _UNSET) -> Any:
    if c_jac is not _UNSET:
        c_jac = ml.ml_copy(c_jac)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, jacobiIntegerConversion, c_jac, alpha, beta, gam, delta)
    c_jac = _out_0
    A = _out_1
    B = _out_2
    if ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_sub(A, gam)), 1e-15)):
        c_jac = jacobiFractionalConversion(c_jac, A, B, gam)
    if ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_sub(B, delta)), 1e-15)):
        c_jac = ml.ml_set_cow(c_jac, ml.ml_neg(ml.ml_get(c_jac, ml.ml_colon(2, ml.ml_end(c_jac, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(c_jac, 0, 1), 2))
        c_jac = jacobiFractionalConversion(c_jac, B, gam, delta)
        c_jac = ml.ml_set_cow(c_jac, ml.ml_neg(ml.ml_get(c_jac, ml.ml_colon(2, ml.ml_end(c_jac, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(c_jac, 0, 1), 2))
    return c_jac

def jacobiFractionalConversion(v: Any = _UNSET, alpha: Any = _UNSET, beta: Any = _UNSET, gam: Any = _UNSET) -> Any:
    c_jac = ml.ml_empty()
    D1 = ml.ml_empty()
    D2 = ml.ml_empty()
    T_row = ml.ml_empty()
    vals = ml.ml_empty()
    Lambda1 = (lambda alpha=alpha, beta=beta, gam=gam: (lambda z: ml.exp(ml.ml_sub(ml.gammaln(ml.ml_add(ml.ml_add(ml.ml_add(z, alpha), beta), 1)), ml.gammaln(ml.ml_add(ml.ml_add(ml.ml_add(z, gam), beta), 2))))))()
    Lambda2 = (lambda alpha=alpha, gam=gam: (lambda z: ml.exp(ml.ml_sub(ml.gammaln(ml.ml_sub(ml.ml_add(z, alpha), gam)), ml.gammaln(ml.ml_add(z, 1))))))()
    Lambda3 = (lambda beta=beta, gam=gam: (lambda z: ml.exp(ml.ml_sub(ml.gammaln(ml.ml_add(ml.ml_add(ml.ml_add(z, gam), beta), 1)), ml.gammaln(ml.ml_add(ml.ml_add(z, beta), 1))))))()
    Lambda4 = (lambda alpha=alpha, beta=beta: (lambda z: ml.exp(ml.ml_sub(ml.gammaln(ml.ml_add(ml.ml_add(z, beta), 1)), ml.gammaln(ml.ml_add(ml.ml_add(ml.ml_add(z, alpha), beta), 1))))))()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, v)
    N = _out_0
    numCols = _out_1
    if ml.ml_bool(ml.ml_eq(N, 1)):
        c_jac = v
        return c_jac
    D1 = ml.spdiags(ml.ml_ctranspose(ml.ml_times(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_mtimes(2, ml.ml_colon(0, ml.ml_sub(N, 1))), gam), beta), 1), ml.ml_get(Lambda3, ml.ml_horzcat(1, ml.ml_colon(1, ml.ml_sub(N, 1)))))), 0, N, N)
    D1 = ml.ml_set_cow(D1, 1, 1, 1)
    D2 = ml.ml_mtimes(ml.ml_rdivide(1, ml.gamma(ml.ml_sub(alpha, gam))), ml.spdiags(ml.ml_ctranspose(ml.ml_get(Lambda4, ml.ml_horzcat(1, ml.ml_colon(1, ml.ml_sub(N, 1))))), 0, N, N))
    D2 = ml.ml_set_cow(D2, 0, 1, 1)
    vals = ml.ml_ctranspose(ml.ml_get(Lambda1, ml.ml_horzcat(1, ml.ml_colon(1, ml.ml_sub(ml.ml_mtimes(2, N), 1)))))
    vals = ml.ml_set_cow(vals, 0, 1)
    d = ml.ml_get(vals, ml.ml_colon(1, ml.ml_end(vals, 0, 1), 2))
    pivotValues = ml.ml_empty()
    C = ml.ml_empty()
    tol = ml.ml_mtimes(1e-14, ml.log(N))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, d)
    mx = _out_0
    idx = _out_1
    while ml.ml_bool(ml.ml_gt(mx, tol)):
        newCol = ml.ml_get(vals, ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)))
        if ml.ml_bool(ml.ml_gt(ml.size(C, 2), 0)):
            newCol = ml.ml_sub(newCol, ml.ml_mtimes(C, ml.ml_times(ml.ml_transpose(ml.ml_get(C, idx, ml.ML_COLON)), pivotValues)))
        pivotValues = ml.ml_vertcat(pivotValues, ml.ml_rdivide(1, mx))
        C = ml.ml_horzcat(C, newCol)
        d = ml.ml_sub(d, ml.ml_rdivide(ml.ml_power(newCol, 2), mx))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, d)
        mx = _out_0
        idx = _out_1
    sz = ml.size(C, 2)
    C = ml.ml_mtimes(C, ml.spdiags(ml.sqrt(pivotValues), 0, sz, sz))
    if ml.ml_bool(ml.ml_eq(sz, 1)):
        C = ml.full(C)
    T_row = ml.ml_get(Lambda2, ml.ml_horzcat(1, ml.ml_colon(1, ml.ml_sub(N, 1))))
    T_row = ml.ml_set_cow(T_row, ml.ml_mrdivide(ml.gamma(ml.ml_add(ml.ml_sub(alpha, gam), 1)), ml.ml_sub(alpha, gam)), 1)
    Z = ml.ml_vertcat(ml.ml_get(T_row, 1), ml.zeros(ml.ml_sub(N, 1), 1))
    a = ml.fft(ml.ml_vertcat(Z, ml.ml_ctranspose(ml.ml_get(T_row, ml.ml_colon(ml.ml_end(T_row, 0, 1), 2, ml.ml_neg(1))))))
    c_jac = ml.ml_mtimes(D2, v)
    for k in ml.ml_iter(ml.ml_colon(1, numCols)):
        tmp1 = ml.bsxfun(ml.ml_times, C, ml.ml_get(c_jac, ml.ML_COLON, k))
        f1 = ml.fft(tmp1, ml.ml_sub(ml.ml_mtimes(2, N), 1), 1)
        tmp2 = ml.bsxfun(ml.ml_times, f1, a)
        b = ml.ifft(tmp2)
        c_jac = ml.ml_set_cow(c_jac, ml.ml_mtimes(D1, ml.sum(ml.ml_times(ml.ml_get(b, ml.ml_colon(1, N), ml.ML_COLON), C), 2)), ml.ML_COLON, k)
    Matrow1 = ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_rdivide(ml.gamma(ml.ml_add(ml.ml_add(gam, beta), 2)), ml.gamma(ml.ml_add(beta, 1))), ml.ml_ctranspose(ml.diag(D2))), T_row), ml.ml_ctranspose(ml.ml_get(vals, ml.ml_colon(1, N))))
    c_jac = ml.ml_set_cow(c_jac, ml.ml_add(ml.ml_mtimes(Matrow1, v), ml.ml_get(v, 1, ml.ML_COLON)), 1, ml.ML_COLON)
    return c_jac

def jacobiIntegerConversion(c_jac: Any = _UNSET, alpha: Any = _UNSET, beta: Any = _UNSET, gam: Any = _UNSET, delta: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        while ml.ml_bool(ml.ml_le(alpha, ml.ml_sub(gam, 1))):
            c_jac = RightJacobiConversion(c_jac, alpha, beta)
            alpha = ml.ml_add(alpha, 1)
        while ml.ml_bool(ml.ml_ge(alpha, ml.ml_add(gam, 1))):
            c_jac = LeftJacobiConversion(c_jac, ml.ml_sub(alpha, 1), beta)
            alpha = ml.ml_sub(alpha, 1)
        while ml.ml_bool(ml.ml_le(beta, ml.ml_sub(delta, 1))):
            c_jac = UpJacobiConversion(c_jac, alpha, beta)
            beta = ml.ml_add(beta, 1)
        while ml.ml_bool(ml.ml_ge(beta, ml.ml_add(delta, 1))):
            c_jac = DownJacobiConversion(c_jac, alpha, ml.ml_sub(beta, 1))
            beta = ml.ml_sub(beta, 1)
        return ml.ml_return_n(_nargout, c_jac, alpha, beta)

def UpJacobiConversion(v: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET) -> Any:
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, v)
    N = _out_0
    M = _out_1
    d1 = ml.ml_transpose(ml.ml_horzcat(1, ml.ml_mrdivide(ml.ml_add(ml.ml_add(a, b), 2), ml.ml_add(ml.ml_add(a, b), 3)), ml.ml_rdivide(ml.ml_colon(ml.ml_add(ml.ml_add(a, b), 3), ml.ml_add(ml.ml_add(a, b), N)), ml.ml_colon(ml.ml_add(ml.ml_add(a, b), 5), ml.ml_sub(ml.ml_add(ml.ml_add(a, b), ml.ml_mtimes(2, N)), 1), 2))))
    d2 = ml.ml_transpose(ml.ml_rdivide(ml.ml_colon(ml.ml_add(a, 1), ml.ml_sub(ml.ml_add(a, N), 1)), ml.ml_colon(ml.ml_add(ml.ml_add(a, b), 3), ml.ml_sub(ml.ml_add(ml.ml_add(a, b), ml.ml_mtimes(2, N)), 1), 2)))
    D1 = ml.spdiags(d1, 0, N, N)
    D2 = ml.spdiags(d2, 0, ml.ml_sub(N, 1), ml.ml_sub(N, 1))
    v = ml.ml_add(ml.ml_mtimes(D1, v), ml.ml_vertcat(ml.ml_mtimes(D2, ml.ml_get(v, ml.ml_colon(2, ml.ml_end(v, 0, 2)), ml.ML_COLON)), ml.zeros(1, M)))
    return v

def DownJacobiConversion(v: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET) -> Any:
    N = ml.length(v)
    topRow = ml.ml_horzcat(1, ml.ml_mrdivide(ml.ml_add(a, 1), ml.ml_add(ml.ml_add(a, b), 2)), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_add(a, 1), ml.ml_add(ml.ml_add(a, b), 2)), ml.cumprod(ml.ml_rdivide(ml.ml_colon(ml.ml_add(a, 2), ml.ml_sub(ml.ml_add(a, N), 1)), ml.ml_colon(ml.ml_add(ml.ml_add(a, b), 3), ml.ml_add(ml.ml_add(a, b), N))))))
    topRow = ml.ml_times(ml.ml_power(ml.ml_neg(1), ml.ml_colon(0, ml.ml_sub(N, 1))), topRow)
    tmp = ml.bsxfun(ml.ml_times, topRow, ml.ml_transpose(v))
    vecsum = ml.fliplr(ml.cumsum(ml.fliplr(tmp), 2))
    ratios = ml.ml_times(ml.ml_rdivide(ml.ml_colon(ml.ml_add(ml.ml_add(a, b), 5), ml.ml_sub(ml.ml_add(ml.ml_add(a, b), ml.ml_mtimes(2, N)), 1), 2), ml.ml_colon(ml.ml_add(ml.ml_add(a, b), 3), ml.ml_add(ml.ml_add(a, b), N))), ml.ml_rdivide(1, ml.ml_get(topRow, ml.ml_colon(3, ml.ml_end(topRow, 0, 1)))))
    ratios = ml.ml_horzcat(1, ml.ml_mrdivide(ml.ml_neg(ml.ml_add(ml.ml_add(a, b), 3)), ml.ml_add(a, 1)), ratios)
    v = ml.ml_transpose(ml.bsxfun(ml.ml_times, ratios, vecsum))
    return v

def RightJacobiConversion(v: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET) -> Any:
    if v is not _UNSET:
        v = ml.ml_copy(v)
    v = ml.ml_set_cow(v, ml.ml_neg(ml.ml_get(v, ml.ml_colon(2, ml.ml_end(v, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(v, 0, 1), 2))
    v = UpJacobiConversion(v, b, a)
    v = ml.ml_set_cow(v, ml.ml_neg(ml.ml_get(v, ml.ml_colon(2, ml.ml_end(v, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(v, 0, 1), 2))
    return v

def LeftJacobiConversion(v: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET) -> Any:
    if v is not _UNSET:
        v = ml.ml_copy(v)
    v = ml.ml_set_cow(v, ml.ml_neg(ml.ml_get(v, ml.ml_colon(2, ml.ml_end(v, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(v, 0, 1), 2))
    v = DownJacobiConversion(v, b, a)
    v = ml.ml_set_cow(v, ml.ml_neg(ml.ml_get(v, ml.ml_colon(2, ml.ml_end(v, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(v, 0, 1), 2))
    return v
