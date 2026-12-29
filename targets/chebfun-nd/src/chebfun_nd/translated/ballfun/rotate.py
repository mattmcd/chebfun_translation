"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/rotate.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def rotate(f: Any = _UNSET, phi: Any = _UNSET, theta: Any = _UNSET, psi: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, phi, theta, psi) if _a is not _UNSET])
    F = ml.ml_empty()
    G = ml.ml_empty()
    lam = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        return f
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        return f
    elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
        theta = 0
        psi = 0
    elif ml.ml_bool(ml.ml_eq(_nargin, 3)):
        psi = 0
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, f)
    m = _out_0
    n = _out_1
    p = _out_2
    P = ml.max(n, p)
    N = ml.ml_add(P, ml.mod(P, 2))
    P = ml.ml_add(ml.ceil(ml.ml_mrdivide(P, 2)), 2)
    P = ml.ml_add(P, ml.mod(P, 2))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, trigpts(N, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)), ml.linspace(0, ml.pi, P))
    lam = _out_0
    th = _out_1
    lam = ml.ml_set_cow(lam, 0, 1, ml.ML_COLON)
    lam = ml.ml_set_cow(lam, 0, P, ml.ML_COLON)
    x = ml.ml_times(ml.cos(lam), ml.sin(th))
    y = ml.ml_times(ml.sin(lam), ml.sin(th))
    z = ml.cos(th)
    D = ml.ml_vertcat(ml.ml_horzcat(ml.cos(phi), ml.sin(phi), 0), ml.ml_horzcat(ml.ml_neg(ml.sin(phi)), ml.cos(phi), 0), ml.ml_horzcat(0, 0, 1))
    C = ml.ml_vertcat(ml.ml_horzcat(1, 0, 0), ml.ml_horzcat(0, ml.cos(theta), ml.sin(theta)), ml.ml_horzcat(0, ml.ml_neg(ml.sin(theta)), ml.cos(theta)))
    B = ml.ml_vertcat(ml.ml_horzcat(ml.cos(psi), ml.sin(psi), 0), ml.ml_horzcat(ml.ml_neg(ml.sin(psi)), ml.cos(psi), 0), ml.ml_horzcat(0, 0, 1))
    R = ml.ml_mtimes(ml.ml_mtimes(B, C), D)
    u = ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_get(R, 1, 1), x), ml.ml_mtimes(ml.ml_get(R, 1, 2), y)), ml.ml_mtimes(ml.ml_get(R, 1, 3), z))
    v = ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_get(R, 2, 1), x), ml.ml_mtimes(ml.ml_get(R, 2, 2), y)), ml.ml_mtimes(ml.ml_get(R, 2, 3), z))
    w = ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_get(R, 3, 1), x), ml.ml_mtimes(ml.ml_get(R, 3, 2), y)), ml.ml_mtimes(ml.ml_get(R, 3, 3), z))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.cart2sph, u, v, w)
    lam = _out_0
    th = _out_1
    th = ml.ml_sub(ml.ml_mrdivide(ml.pi, 2), th)
    m = ml.ml_add(m, ml.ml_sub(1, ml.mod(m, 2)))
    n = ml.ml_add(n, ml.ml_sub(1, ml.mod(n, 2)))
    p = ml.ml_add(p, ml.ml_sub(1, ml.mod(p, 2)))
    F = ml.ml_dispatch('coeffs3', f, m, n, p)
    for k in ml.ml_iter(ml.ml_colon(1, p)):
        F = ml.ml_set_cow(F, chebtech2.coeffs2vals(ml.ml_get(F, ml.ML_COLON, ml.ML_COLON, k)), ml.ML_COLON, ml.ML_COLON, k)
    F = ml.ml_get(F, ml.ml_colon(ml.ceil(ml.ml_mrdivide(m, 2)), ml.ml_end(F, 0, 3)), ml.ML_COLON, ml.ML_COLON)
    m = ml.ceil(ml.ml_mrdivide(m, 2))
    F = ml.permute(F, ml.ml_horzcat(2, 3, 1))
    G = ml.zeros(N, P, m)
    for k in ml.ml_iter(ml.ml_colon(1, m)):
        Fk = ml.ml_get(F, ml.ML_COLON, ml.ML_COLON, k)
        G = ml.ml_set_cow(G, ml.ml_transpose(fastSphereEval(ml.ml_transpose(Fk), lam, th)), ml.ML_COLON, ml.ML_COLON, k)
    G = ml.permute(G, ml.ml_horzcat(3, 1, 2))
    f = ballfun(G)
    return f

def fastSphereEval(f: Any = _UNSET, lambda_: Any = _UNSET, theta: Any = _UNSET) -> Any:
    vals = ml.ml_empty()
    FFT_cols = ml.ml_empty()
    FFT_rows = ml.ml_empty()
    X = ml.ml_empty()
    Y = ml.ml_empty()
    breaks = ml.ml_empty()
    tol = ml.ml_mtimes(10, ml.eps)
    lambda_ = ml.ml_mrdivide(ml.ml_neg(lambda_), ml.ml_mtimes(2, ml.pi))
    theta = ml.ml_mrdivide(ml.ml_neg(theta), ml.ml_mtimes(2, ml.pi))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, lambda_)
    M = _out_0
    N = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, f)
    m = _out_0
    n = _out_1
    C = f
    D = ml.eye(n, n)
    R = ml.eye(n, n)
    rk = ml.size(D, 1)
    lambda_ = ml.ml_get(lambda_, ml.ML_COLON)
    theta = ml.ml_get(theta, ml.ML_COLON)
    xj = ml.ml_mrdivide(ml.round(ml.ml_mtimes(n, lambda_)), n)
    xt = ml.ml_add(ml.mod(ml.round(ml.ml_mtimes(n, lambda_)), n), 1)
    yj = ml.ml_mrdivide(ml.round(ml.ml_mtimes(m, theta)), m)
    yt = ml.ml_add(ml.mod(ml.round(ml.ml_mtimes(m, theta)), m), 1)
    mm = ml.ml_colon(ml.ml_neg(ml.floor(ml.ml_mrdivide(m, 2))), ml.floor(ml.ml_mrdivide(m, 2)))
    nn = ml.ml_colon(ml.ml_neg(ml.floor(ml.ml_mrdivide(n, 2))), ml.floor(ml.ml_mrdivide(n, 2)))
    er = ml.ml_mtimes(m, ml.ml_sub(theta, yj))
    gam = ml.norm(er, ml.inf)
    xi = ml.log(ml.ml_mrdivide(ml.ml_mrdivide(ml.log(ml.ml_mrdivide(10, tol)), gam), 7))
    lw = ml.ml_sub(ml.ml_add(ml.ml_add(ml.ml_sub(xi, ml.log(xi)), ml.ml_mrdivide(ml.log(xi), xi)), ml.ml_mrdivide(ml.ml_mtimes(0.5, ml.ml_mpower(ml.log(xi), 2)), ml.ml_mpower(xi, 2))), ml.ml_mrdivide(ml.log(xi), ml.ml_mpower(xi, 2)))
    K1 = ml.ceil(ml.ml_mtimes(ml.ml_mtimes(5, gam), ml.exp(lw)))
    Dy = ml.diag(ml.ml_power(1j, ml.ml_colon(0, ml.ml_sub(K1, 1))))
    invDy = ml.diag(ml.ml_power(ml.ml_rdivide(1, 1j), ml.ml_colon(0, ml.ml_sub(K1, 1))))
    U1 = ml.real(ml.ml_mtimes(ml.ml_mtimes(chebT(ml.ml_sub(K1, 1), ml.ml_mrdivide(er, gam)), besselCoeffs(K1, gam)), Dy))
    V1 = ml.ml_mtimes(chebT(ml.ml_sub(K1, 1), ml.ml_mrdivide(ml.ml_mtimes(2, ml.ml_ctranspose(mm)), m)), invDy)
    er = ml.ml_mtimes(n, ml.ml_sub(lambda_, xj))
    gam = ml.norm(er, ml.inf)
    xi = ml.log(ml.ml_mrdivide(ml.ml_mrdivide(ml.log(ml.ml_mrdivide(10, tol)), gam), 7))
    lw = ml.ml_sub(ml.ml_add(ml.ml_add(ml.ml_sub(xi, ml.log(xi)), ml.ml_mrdivide(ml.log(xi), xi)), ml.ml_mrdivide(ml.ml_mtimes(0.5, ml.ml_mpower(ml.log(xi), 2)), ml.ml_mpower(xi, 2))), ml.ml_mrdivide(ml.log(xi), ml.ml_mpower(xi, 2)))
    K2 = ml.ceil(ml.ml_mtimes(ml.ml_mtimes(5, gam), ml.exp(lw)))
    Dx = ml.diag(ml.ml_power(1j, ml.ml_colon(0, ml.ml_sub(K2, 1))))
    invDx = ml.diag(ml.ml_power(ml.ml_rdivide(1, 1j), ml.ml_colon(0, ml.ml_sub(K2, 1))))
    U2 = ml.real(ml.ml_mtimes(ml.ml_mtimes(chebT(ml.ml_sub(K2, 1), ml.ml_mrdivide(er, gam)), besselCoeffs(K2, gam)), Dx))
    V2 = ml.ml_mtimes(chebT(ml.ml_sub(K2, 1), ml.ml_mrdivide(ml.ml_mtimes(2, ml.ml_ctranspose(nn)), n)), invDx)
    FFT_cols = ml.zeros(m, rk, K1)
    for s in ml.ml_iter(ml.ml_colon(1, K1)):
        CV1 = ml.bsxfun(ml.ml_times, C, ml.ml_get(V1, ml.ML_COLON, s))
        FFT_cols = ml.ml_set_cow(FFT_cols, ml.fft(ml.ifftshift(CV1, 1)), ml.ML_COLON, ml.ML_COLON, s)
    FFT_rows = ml.zeros(rk, n, K2)
    for r in ml.ml_iter(ml.ml_colon(1, K2)):
        RV2 = ml.ml_transpose(ml.bsxfun(ml.ml_times, R, ml.ml_get(V2, ml.ML_COLON, r)))
        FFT_rows = ml.ml_set_cow(FFT_rows, ml.ml_mtimes(D, ml.fft(ml.ifftshift(RV2, 2), ml.ml_empty(), 2)), ml.ML_COLON, ml.ML_COLON, r)
    XX = ml.permute(FFT_rows, ml.ml_horzcat(1, 3, 2))
    YY = ml.permute(FFT_cols, ml.ml_horzcat(3, 2, 1))
    X = ml.cell(n, 1)
    for k in ml.ml_iter(ml.ml_colon(1, n)):
        X = ml.ml_cell_set(X, ml.ml_get(XX, ml.ML_COLON, ml.ML_COLON, k), k)
    Y = ml.cell(ml.size(YY, 3), 1)
    for k in ml.ml_iter(ml.ml_colon(1, m)):
        Y = ml.ml_cell_set(Y, ml.ml_get(YY, ml.ML_COLON, ml.ML_COLON, k), k)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ind2sub, ml.ml_horzcat(m, n), ml.ml_add(ml.ml_get(yt, ml.ML_COLON), ml.ml_mtimes(m, ml.ml_sub(ml.ml_get(xt, ml.ML_COLON), 1))))
    ii = _out_0
    jj = _out_1
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.unique, ml.ml_horzcat(ii, jj), 'rows')
    c = _out_0
    ic = _out_2
    Y = ml.ml_get(Y, ml.ml_get(c, ml.ML_COLON, 1))
    X = ml.ml_get(X, ml.ml_get(c, ml.ML_COLON, 2))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, ic)
    srt_ic = _out_0
    idic = _out_1
    breaks = ml.find(ml.diff(srt_ic))
    breaks = ml.ml_set_cow(breaks, ml.numel(idic), ml.ml_add(ml.ml_end(breaks, 0, 1), 1))
    cnt = 1
    ov = ml.ones(K2, 1)
    vals = ml.zeros(M, N)
    for idx in ml.ml_iter(ml.ml_colon(1, ml.size(c, 1))):
        kk = ml.ml_get(idic, ml.ml_colon(cnt, ml.ml_get(breaks, idx)))
        A = ml.ml_mtimes(ml.ml_get(U1, kk, ml.ML_COLON), ml.ml_cell_get(Y, idx))
        vals = ml.ml_set_cow(vals, ml.ml_mtimes(ml.ml_times(ml.ml_get(U2, kk, ml.ML_COLON), ml.ml_mtimes(A, ml.ml_cell_get(X, idx))), ov), kk)
        cnt = ml.ml_add(ml.ml_get(breaks, idx), 1)
    return vals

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
    if ml.ml_bool(ml.ml_eq(n, 1)):
        return T
    T = ml.ml_set_cow(T, x, ml.ML_COLON, 2)
    twoX = ml.ml_mtimes(2, x)
    for k in ml.ml_iter(ml.ml_colon(2, n)):
        T = ml.ml_set_cow(T, ml.ml_sub(ml.ml_times(twoX, ml.ml_get(T, ml.ML_COLON, k)), ml.ml_get(T, ml.ML_COLON, ml.ml_sub(k, 1))), ml.ML_COLON, ml.ml_add(k, 1))
    return T
