"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/nufft.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def nufft(c: Any = _UNSET, x: Any = _UNSET, omega: Any = _UNSET, type: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (c, x, omega, type) if _a is not _UNSET])
        f = ml.ml_empty()
        p = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            p = (lambda coeffs: ml.fft(coeffs))
            f = ml.ml_get(p, c)
        elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
            _out_0, _out_1 = ml.ml_call_nargout(2, nufft2, c, x, ml.eps)
            f = _out_0
            p = _out_1
        elif ml.ml_bool(ml.ml_eq(_nargin, 3)):
            type = omega
            if ml.ml_bool(ml.ml_eq(ml.numel(type), 1)):
                if ml.ml_bool(ml.ml_eq(type, 1)):
                    _out_0, _out_1 = ml.ml_call_nargout(2, nufft1, c, x, ml.eps)
                    f = _out_0
                    p = _out_1
                elif ml.ml_bool(ml.ml_eq(type, 2)):
                    _out_0, _out_1 = ml.ml_call_nargout(2, nufft2, c, x, ml.eps)
                    f = _out_0
                    p = _out_1
                elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(type, 1)) and ml.ml_bool(ml.ml_gt(type, 0)))) and ml.ml_bool(ml.ml_gt(ml.numel(c), 1)))):
                    tol = type
                    _out_0, _out_1 = ml.ml_call_nargout(2, nufft1, c, x, tol)
                    f = _out_0
                    p = _out_1
                elif ml.ml_bool(ml.ml_eq(ml.numel(c), 1)):
                    _out_0, _out_1 = ml.ml_call_nargout(2, nufft3, c, x, type, ml.eps)
                    f = _out_0
                    p = _out_1
                else:
                    ml.error('CHEBFUN:CHEBFUN:nufft:type', 'Unrecognised NUFFT type.')
            elif ml.ml_bool(ml.ml_eq(ml.numel(type), ml.size(c, 1))):
                _out_0, _out_1 = ml.ml_call_nargout(2, nufft3, c, x, omega, ml.eps)
                f = _out_0
                p = _out_1
            else:
                ml.error('CHEBFUN:CHEBFUN:nufft:syntax', 'Unrecognised number of arguments to NUFFT.')
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 4)) and ml.ml_bool(ml.ml_eq(type, 3)))):
            _out_0, _out_1 = ml.ml_call_nargout(2, nufft3, c, x, omega, ml.eps)
            f = _out_0
            p = _out_1
        return ml.ml_return_n(_nargout, f, p)

def nufft1(c: Any = _UNSET, omega: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        f = ml.ml_empty()
        pfun = ml.ml_empty()
        def p(c: Any = _UNSET) -> Any:
            pc = ml.ml_empty()
            I = ml.speye(ml.numel(c))
            cK = ml.repmat(c, 1, K)
            tmp1 = ml.conj(ml.ml_times(cK, u))
            tmp1 = ml.full(ml.ml_mtimes(ml.ml_get(I, ml.ML_COLON, t), tmp1))
            tmp2 = ml.conj(ml.ifft(tmp1, ml.ml_empty(), 1))
            pc = ml.ml_mtimes(N, ml.sum(ml.ml_times(v, tmp2), 2))
            return pc

        N = ml.size(omega, 1)
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, algorithmicParameters, ml.ml_mrdivide(omega, N), ml.size(c, 1), tol)
        t = _out_1
        K = _out_3
        _out_0, _out_1 = ml.ml_call_nargout(2, constructAK, ml.ml_mrdivide(omega, N), ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(N, 1))), K)
        u = _out_0
        v = _out_1
        f = p(c)
        pfun = p
        return ml.ml_return_n(_nargout, f, pfun)

def nufft2(c: Any = _UNSET, x: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        f = ml.ml_empty()
        pfun = ml.ml_empty()
        def p(c: Any = _UNSET) -> Any:
            pc = ml.ml_empty()
            cK = ml.repmat(c, 1, K)
            tmp = ml.fft(ml.ml_times(cK, v), ml.ml_empty(), 1)
            tmp = ml.ml_get(tmp, t, ml.ML_COLON)
            pc = ml.sum(ml.ml_times(u, tmp), 2)
            return pc

        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, algorithmicParameters, x, ml.size(c, 1), tol)
        t = _out_1
        K = _out_3
        _out_0, _out_1 = ml.ml_call_nargout(2, constructAK, x, ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(ml.size(c, 1), 1))), K)
        u = _out_0
        v = _out_1
        f = p(c)
        pfun = p
        return ml.ml_return_n(_nargout, f, pfun)

def nufft3(c: Any = _UNSET, x: Any = _UNSET, omega: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        f = ml.ml_empty()
        p = ml.ml_empty()
        N = ml.size(x, 1)
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, algorithmicParameters, x, ml.size(c, 1), tol)
        s = _out_0
        t = _out_1
        K = _out_3
        t_vec = ml.ml_sub(t, 1)
        _out_0, _out_1 = ml.ml_call_nargout(2, constructAK, x, omega, K)
        u = _out_0
        v = _out_1
        On = ml.ones(N, 1)
        D1 = ml.repmat(ml.ml_sub(On, ml.ml_mrdivide(ml.ml_sub(s, t_vec), N)), 1, K)
        D2 = ml.repmat(ml.ml_mrdivide(ml.ml_sub(s, t_vec), N), 1, K)
        D3 = ml.repmat(ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(2), ml.pi), 1j), omega)), 1, K)
        u = ml.ml_horzcat(ml.ml_times(D1, u), ml.ml_times(D2, u))
        v = ml.ml_horzcat(v, ml.ml_times(D3, v))
        _out_0, _out_1 = ml.ml_call_nargout(2, nufft1, ml.ml_times(ml.ml_get(v, ml.ML_COLON, 1), c), omega, ml.eps)
        f = _out_0
        p1 = _out_1
        f = ml.ml_times(ml.ml_get(u, ml.ML_COLON, 1), ml.ml_get(f, t, ml.ML_COLON))
        for s in ml.ml_iter(ml.ml_colon(2, ml.size(u, 2))):
            tmp1 = ml.ml_get(p1, ml.ml_times(ml.ml_get(v, ml.ML_COLON, s), c))
            f = ml.ml_add(f, ml.ml_times(ml.ml_get(u, ml.ML_COLON, s), ml.ml_get(tmp1, t, ml.ML_COLON)))
        p = ml.ml_empty()
        return ml.ml_return_n(_nargout, f, p)

def algorithmicParameters(x: Any = _UNSET, N: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        s = ml.ml_empty()
        t = ml.ml_empty()
        gam = ml.ml_empty()
        K = ml.ml_empty()
        s = ml.round(ml.ml_mtimes(N, x))
        t = ml.ml_add(ml.mod(s, N), 1)
        gam = ml.norm(ml.ml_sub(ml.ml_mtimes(N, x), s), ml.inf)
        if ml.ml_bool(ml.ml_gt(_nargout, 3)):
            xi = ml.log(ml.ml_mrdivide(ml.ml_mrdivide(ml.log(ml.ml_mrdivide(10, tol)), gam), 7))
            lw = ml.ml_sub(ml.ml_add(ml.ml_add(ml.ml_sub(xi, ml.log(xi)), ml.ml_mrdivide(ml.log(xi), xi)), ml.ml_mrdivide(ml.ml_mtimes(0.5, ml.ml_mpower(ml.log(xi), 2)), ml.ml_mpower(xi, 2))), ml.ml_mrdivide(ml.log(xi), ml.ml_mpower(xi, 2)))
            K = ml.ceil(ml.ml_mtimes(ml.ml_mtimes(5, gam), ml.exp(lw)))
        return ml.ml_return_n(_nargout, s, t, gam, K)

def constructAK(x: Any = _UNSET, omega: Any = _UNSET, K: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        u = ml.ml_empty()
        v = ml.ml_empty()
        N = ml.size(omega, 1)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, algorithmicParameters, x, N)
        s = _out_0
        gam = _out_2
        er = ml.ml_sub(ml.ml_mtimes(N, x), s)
        scl = ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(1j), ml.pi), er))
        u = ml.ml_times(ml.repmat(scl, 1, K), ml.ml_mtimes(chebT(ml.ml_sub(K, 1), ml.ml_mrdivide(er, gam)), besselCoeffs(K, gam)))
        v = chebT(ml.ml_sub(K, 1), ml.ml_sub(ml.ml_mrdivide(ml.ml_mtimes(2, omega), N), 1))
        return ml.ml_return_n(_nargout, u, v)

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
