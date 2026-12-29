"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/cheb2leg.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cheb2leg(c_cheb: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    c_leg = ml.ml_empty()
    normalize = ml.false
    if ml.ml_bool(ml.any(ml.strncmpi(varargin, 'normalize', 4))):
        normalize = ml.true
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, c_cheb)
    N = _out_0
    n = _out_1
    if ml.ml_bool(ml.ml_lt(N, 2)):
        c_leg = c_cheb
    elif ml.ml_bool(ml.ml_lt(N, 513)):
        c_leg = cheb2leg_direct(c_cheb, normalize)
    else:
        c_leg = cheb2leg_fast(c_cheb, normalize)
    return c_leg

def cheb2leg_fast(c_cheb: Any = _UNSET, normalize: Any = _UNSET) -> Any:
    c_leg = ml.ml_empty()
    L_row1 = ml.ml_empty()
    T_row2 = ml.ml_empty()
    vals = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, c_cheb)
    N = _out_0
    n = _out_1
    vals = ml.ml_vertcat(ml.sqrt(ml.pi), ml.ml_mrdivide(2, ml.sqrt(ml.pi)), ml.zeros(ml.ml_sub(ml.ml_mtimes(2, N), 2), 1))
    for i in ml.ml_iter(ml.ml_colon(2, ml.ml_mtimes(2, ml.ml_sub(N, 1)), 2)):
        vals = ml.ml_set_cow(vals, ml.ml_mtimes(ml.ml_get(vals, ml.ml_sub(i, 1)), ml.ml_sub(1, ml.ml_mrdivide(1, i))), ml.ml_add(i, 1))
        vals = ml.ml_set_cow(vals, ml.ml_mtimes(ml.ml_get(vals, i), ml.ml_sub(1, ml.ml_mrdivide(1, ml.ml_add(i, 1)))), ml.ml_add(i, 2))
    num = ml.ml_colon(0, ml.ml_sub(N, 1))
    l1 = ml.ml_rdivide(ml.ml_horzcat(1, 1, ml.ml_ctranspose(ml.ml_get(vals, ml.ml_colon(1, ml.ml_sub(N, 2))))), num)
    l2 = ml.ml_rdivide(ml.ml_horzcat(1, ml.ml_ctranspose(ml.ml_get(vals, ml.ml_colon(1, ml.ml_sub(N, 1))))), ml.ml_add(num, 1))
    L_row1 = ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_neg(0.5), num), l1), l2)
    L_row1 = ml.ml_set_cow(L_row1, 0, ml.ml_colon(2, ml.ml_end(L_row1, 0, 1), 2))
    L_row1 = ml.ml_set_cow(L_row1, 1, 1)
    num = ml.ml_ctranspose(ml.ml_colon(1, ml.ml_sub(N, 1)))
    d = ml.ml_times(ml.ml_get(vals, ml.ml_mtimes(2, num)), ml.ml_rdivide(ml.ml_power(num, 2), ml.ml_add(ml.ml_mtimes(2, num), 1)))
    pivotValues = ml.ml_empty()
    C = ml.ml_empty()
    tol = ml.ml_mtimes(1e-14, ml.log(N))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, d)
    mx = _out_0
    idx = _out_1
    while ml.ml_bool(ml.ml_gt(mx, tol)):
        newCol = ml.ml_times(ml.ml_get(vals, ml.ml_colon(ml.ml_add(idx, 1), ml.ml_sub(ml.ml_add(idx, N), 1))), ml.ml_rdivide(ml.ml_times(num, ml.ml_get(num, idx)), ml.ml_add(ml.ml_add(idx, num), 1)))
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
    T_row2 = ml.ml_rdivide(ml.ml_horzcat(0, 0, ml.ml_ctranspose(ml.ml_get(vals, ml.ml_colon(1, ml.ml_sub(N, 3))))), ml.ml_sub(ml.ml_ctranspose(num), 1))
    T_row2 = ml.ml_set_cow(T_row2, 0, ml.ml_horzcat(1, ml.ml_colon(2, ml.ml_end(T_row2, 0, 1), 2)))
    d = ml.ml_rdivide(ml.ml_mtimes(0.5, ml.sqrt(ml.pi)), ml.ml_get(vals, ml.ml_colon(3, ml.ml_mtimes(2, N), 2)))
    Z = ml.zeros(N, 1)
    c_leg = ml.zeros(N, n)
    scl = ml.ml_rdivide(ml.ml_add(num, ml.ml_mrdivide(1, 2)), num)
    a = ml.fft(ml.ml_vertcat(Z, ml.ml_ctranspose(ml.ml_get(T_row2, ml.ml_colon(ml.ml_end(T_row2, 0, 1), 2, ml.ml_neg(1))))))
    if ml.ml_bool(ml.ml_eq(n, 1)):
        tmp1 = ml.bsxfun(ml.ml_times, C, ml.ml_neg(ml.ml_get(c_cheb, ml.ml_colon(2, ml.ml_end(c_cheb, 0, 1)))))
        f1 = ml.fft(tmp1, ml.ml_sub(ml.ml_mtimes(2, N), 2))
        tmp2 = ml.bsxfun(ml.ml_times, f1, a)
        b = ml.ifft(tmp2)
        b = ml.ml_get(b, ml.ml_colon(1, ml.ml_sub(N, 1)), ml.ML_COLON)
        c_leg = ml.ml_set_cow(c_leg, ml.ml_add(ml.ml_times(scl, ml.sum(ml.ml_times(C, b), 2)), ml.ml_times(d, ml.ml_get(c_cheb, ml.ml_colon(2, ml.ml_end(c_cheb, 0, 1))))), ml.ml_colon(2, ml.ml_end(c_leg, 0, 1)))
    else:
        for k in ml.ml_iter(ml.ml_colon(1, n)):
            tmp1 = ml.bsxfun(ml.ml_times, C, ml.ml_neg(ml.ml_get(c_cheb, ml.ml_colon(2, ml.ml_end(c_cheb, 0, 2)), k)))
            f1 = ml.fft(tmp1, ml.ml_sub(ml.ml_mtimes(2, N), 2), 1)
            tmp2 = ml.bsxfun(ml.ml_times, f1, a)
            b = ml.ifft(tmp2, ml.ml_empty(), 1)
            b = ml.ml_get(b, ml.ml_colon(1, ml.ml_sub(N, 1)), ml.ML_COLON)
            c_leg = ml.ml_set_cow(c_leg, ml.sum(ml.ml_times(C, b), 2), ml.ml_colon(2, ml.ml_end(c_leg, 0, 2)), k)
        c_leg = ml.ml_set_cow(c_leg, ml.ml_add(ml.bsxfun(ml.ml_times, scl, ml.ml_get(c_leg, ml.ml_colon(2, ml.ml_end(c_leg, 0, 2)), ml.ML_COLON)), ml.bsxfun(ml.ml_times, d, ml.ml_get(c_cheb, ml.ml_colon(2, ml.ml_end(c_cheb, 0, 2)), ml.ML_COLON))), ml.ml_colon(2, ml.ml_end(c_leg, 0, 2)), ml.ML_COLON)
    c_leg = ml.ml_set_cow(c_leg, ml.ml_mtimes(L_row1, c_cheb), 1, ml.ML_COLON)
    if ml.ml_bool(normalize):
        c_leg = ml.bsxfun(ml.ml_times, c_leg, ml.ml_rdivide(1, ml.sqrt(ml.ml_add(ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(N, 1))), 0.5))))
    return c_leg

def cheb2leg_direct(c_cheb: Any = _UNSET, normalize: Any = _UNSET) -> Any:
    c_leg = ml.ml_empty()
    L = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, c_cheb)
    N = _out_0
    m = _out_1
    N = ml.ml_sub(N, 1)
    x = ml.cos(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(0.5, ml.pi), ml.ml_transpose(ml.ml_colon(0, ml.ml_mtimes(2, N)))), N))
    f = dct1(ml.ml_vertcat(c_cheb, ml.zeros(N, m)))
    w = ml.ml_transpose(chebtech2.quadwts(ml.ml_add(ml.ml_mtimes(2, N), 1)))
    Pm2 = 1
    Pm1 = x
    L = ml.zeros(ml.ml_add(ml.ml_mtimes(2, N), 1), ml.ml_add(N, 1))
    L = ml.ml_set_cow(L, ml.ml_horzcat(ml.ml_add(1, ml.ml_mtimes(0, x)), x), ml.ML_COLON, ml.ml_colon(1, 2))
    for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(N, 1))):
        P = ml.ml_sub(ml.ml_times(ml.ml_mtimes(ml.ml_sub(2, ml.ml_mrdivide(1, ml.ml_add(k, 1))), Pm1), x), ml.ml_mtimes(ml.ml_sub(1, ml.ml_mrdivide(1, ml.ml_add(k, 1))), Pm2))
        Pm2 = Pm1
        Pm1 = P
        L = ml.ml_set_cow(L, P, ml.ML_COLON, ml.ml_add(2, k))
    scale = ml.ml_mrdivide(ml.ml_add(ml.ml_mtimes(2, ml.ml_transpose(ml.ml_colon(0, N))), 1), 2)
    c_leg = ml.bsxfun(ml.ml_times, ml.ml_mtimes(ml.ml_transpose(L), ml.bsxfun(ml.ml_times, f, w)), scale)
    if ml.ml_bool(normalize):
        c_leg = ml.bsxfun(ml.ml_times, c_leg, ml.ml_rdivide(1, ml.sqrt(ml.ml_add(ml.ml_ctranspose(ml.ml_colon(0, N)), 0.5))))
    return c_leg

def dct1(c: Any = _UNSET) -> Any:
    if c is not _UNSET:
        c = ml.ml_copy(c)
    v = ml.ml_empty()
    c = ml.ml_set_cow(c, ml.ml_mtimes(2, ml.ml_get(c, ml.ml_horzcat(1, ml.ml_end(c, 0, 2)), ml.ML_COLON)), ml.ml_horzcat(1, ml.ml_end(c, 0, 2)), ml.ML_COLON)
    v = chebfun.dct(c, 1)
    return v
