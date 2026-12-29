"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/leg2cheb.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def leg2cheb(c_leg: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    c_cheb = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, c_leg)
    N = _out_0
    n = _out_1
    normalize = ml.false
    if ml.ml_bool(ml.any(ml.strncmpi(varargin, 'normalize', 4))):
        c_leg = ml.bsxfun(ml.ml_times, c_leg, ml.sqrt(ml.ml_add(ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(N, 1))), ml.ml_mrdivide(1, 2))))
    trans = 0
    if ml.ml_bool(ml.any(ml.strncmpi(varargin, 'trans', 4))):
        trans = ml.true
    if ml.ml_bool(ml.ml_lt(N, 2)):
        c_cheb = c_leg
    elif ml.ml_bool(ml.ml_le(N, 512)):
        L = legvandermonde(ml.ml_sub(N, 1), ml.cos(ml.ml_mrdivide(ml.ml_mtimes(ml.pi, ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(N, 1)))), ml.ml_sub(N, 1))))
        if ml.ml_bool(ml.ml_not(trans)):
            c_cheb = idct1(ml.ml_mtimes(L, c_leg))
        else:
            c_cheb = ml.ml_mtimes(ml.ml_transpose(L), idct1(c_leg))
    else:
        c_cheb = leg2cheb_fast(c_leg, trans)
    return c_cheb

def leg2cheb_fast(c_leg: Any = _UNSET, trans: Any = _UNSET) -> Any:
    if c_leg is not _UNSET:
        c_leg = ml.ml_copy(c_leg)
    c_cheb = ml.ml_empty()
    T_row1 = ml.ml_empty()
    vals = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, c_leg)
    N = _out_0
    n = _out_1
    vals = ml.ml_vertcat(ml.sqrt(ml.pi), ml.ml_mrdivide(2, ml.sqrt(ml.pi)), ml.zeros(ml.ml_sub(ml.ml_mtimes(2, N), 2), 1))
    for i in ml.ml_iter(ml.ml_colon(2, ml.ml_mtimes(2, ml.ml_sub(N, 1)), 2)):
        vals = ml.ml_set_cow(vals, ml.ml_mtimes(ml.ml_get(vals, ml.ml_sub(i, 1)), ml.ml_sub(1, ml.ml_mrdivide(1, i))), ml.ml_add(i, 1))
        vals = ml.ml_set_cow(vals, ml.ml_mtimes(ml.ml_get(vals, i), ml.ml_sub(1, ml.ml_mrdivide(1, ml.ml_add(i, 1)))), ml.ml_add(i, 2))
    d = ml.ml_get(vals, ml.ml_colon(1, ml.ml_mtimes(2, N), 2))
    pivotValues = ml.ml_empty()
    C = ml.ml_empty()
    tol = 1e-14
    k = 0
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
    T_row1 = ml.ml_get(vals, ml.ml_colon(1, N))
    T_row1 = ml.ml_set_cow(T_row1, 0, ml.ml_colon(2, ml.ml_end(T_row1, 0, 1), 2))
    Z = ml.zeros(N, 1)
    if ml.ml_bool(ml.ml_not(trans)):
        a = ml.fft(ml.ml_vertcat(ml.ml_get(T_row1, 1), Z, ml.ml_get(T_row1, ml.ml_colon(N, 2, ml.ml_neg(1)))))
    else:
        a = ml.fft(ml.ml_vertcat(ml.ml_get(T_row1, ml.ml_colon(1, N)), Z))
        c_leg = ml.ml_mtimes(ml.ml_mrdivide(2, ml.pi), c_leg)
        c_leg = ml.ml_set_cow(c_leg, ml.ml_mrdivide(ml.ml_get(c_leg, 1, ml.ML_COLON), 2), 1, ml.ML_COLON)
    if ml.ml_bool(ml.ml_eq(n, 1)):
        tmp1 = ml.bsxfun(ml.ml_times, C, c_leg)
        f1 = ml.fft(tmp1, ml.ml_mtimes(2, N))
        tmp2 = ml.bsxfun(ml.ml_times, f1, a)
        b = ml.ifft(tmp2)
        c_cheb = ml.sum(ml.ml_times(ml.ml_get(b, ml.ml_colon(1, N), ml.ML_COLON), C), 2)
    else:
        c_cheb = ml.zeros(N, n)
        for k in ml.ml_iter(ml.ml_colon(1, n)):
            tmp1 = ml.bsxfun(ml.ml_times, C, ml.ml_get(c_leg, ml.ML_COLON, k))
            f1 = ml.fft(tmp1, ml.ml_mtimes(2, N), 1)
            tmp2 = ml.bsxfun(ml.ml_times, f1, a)
            b = ml.ifft(tmp2, ml.ml_empty(), 1)
            c_cheb = ml.ml_set_cow(c_cheb, ml.sum(ml.ml_times(ml.ml_get(b, ml.ml_colon(1, N), ml.ML_COLON), C), 2), ml.ML_COLON, k)
    if ml.ml_bool(ml.ml_not(trans)):
        c_cheb = ml.ml_mtimes(ml.ml_mrdivide(2, ml.pi), c_cheb)
        c_cheb = ml.ml_set_cow(c_cheb, ml.ml_mrdivide(ml.ml_get(c_cheb, 1, ml.ML_COLON), 2), 1, ml.ML_COLON)
    return c_cheb

def legvandermonde(N: Any = _UNSET, x: Any = _UNSET) -> Any:
    L = ml.ml_empty()
    Pm2 = 1
    Pm1 = x
    L = ml.zeros(ml.length(x), ml.ml_add(N, 1))
    L = ml.ml_set_cow(L, ml.ml_horzcat(ml.ml_add(1, ml.ml_mtimes(0, x)), x), ml.ML_COLON, ml.ml_colon(1, 2))
    for n in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(N, 1))):
        P = ml.ml_sub(ml.ml_times(ml.ml_mtimes(ml.ml_sub(2, ml.ml_mrdivide(1, ml.ml_add(n, 1))), Pm1), x), ml.ml_mtimes(ml.ml_sub(1, ml.ml_mrdivide(1, ml.ml_add(n, 1))), Pm2))
        Pm2 = Pm1
        Pm1 = P
        L = ml.ml_set_cow(L, P, ml.ML_COLON, ml.ml_add(2, n))
    return L

def idct1(v: Any = _UNSET) -> Any:
    c = ml.ml_empty()
    c = chebfun.idct(v, 1)
    c = ml.ml_set_cow(c, ml.ml_mtimes(0.5, ml.ml_get(c, ml.ml_horzcat(1, ml.ml_end(c, 0, 2)), ml.ML_COLON)), ml.ml_horzcat(1, ml.ml_end(c, 0, 2)), ml.ML_COLON)
    return c
