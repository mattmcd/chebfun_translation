"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/padeapprox.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def padeapprox(f: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, tol: Any = _UNSET, r: Any = _UNSET, N: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, m, n, tol, r, N) if _a is not _UNSET])
        if f is not _UNSET:
            f = ml.ml_copy(f)
        a = ml.ml_empty()
        b = ml.ml_empty()
        mu = ml.ml_empty()
        nu = ml.ml_empty()
        poles = ml.ml_empty()
        residues = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 4)) or ml.ml_bool(ml.isempty(tol)))):
            tol = 1e-14
        if ml.ml_bool(ml.ml_not(ml.isnumeric(f))):
            if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 5)) or ml.ml_bool(ml.isempty(r)))):
                r = 1
            if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 6)) or ml.ml_bool(ml.isempty(N)))):
                N = 2048
            z = ml.ml_mtimes(r, ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2j, ml.pi), ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(N, 1)))), N)))
            f = ml.ml_mrdivide(ml.fft(ml.ml_get(f, z)), N)
            tc = ml.ml_mtimes(1e-15, ml.norm(f))
            f = ml.ml_set_cow(f, 0, ml.ml_lt(ml.abs(f), tc))
            if ml.ml_bool(ml.ml_lt(ml.norm(ml.imag(f), ml.inf), tc)):
                f = ml.real(f)
            f = ml.ml_rdivide(f, ml.ml_power(r, ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(N, 1)))))
        c = ml.ml_vertcat(ml.ml_get(f, ml.ML_COLON), ml.zeros(ml.ml_sub(ml.ml_add(ml.ml_add(m, n), 1), ml.length(f)), 1))
        c = ml.ml_get(c, ml.ml_colon(1, ml.ml_add(ml.ml_add(m, n), 1)))
        ts = ml.ml_mtimes(tol, ml.norm(c))
        if ml.ml_bool(ml.ml_le(ml.norm(ml.ml_get(c, ml.ml_colon(1, ml.ml_add(m, 1))), ml.inf), ml.ml_mtimes(tol, ml.norm(c, ml.inf)))):
            a = 0
            b = 1
            mu = ml.ml_neg(ml.inf)
            nu = 0
        else:
            row = ml.ml_horzcat(ml.ml_get(c, 1), ml.zeros(1, n))
            col = c
            while ml.ml_bool(ml.true):
                if ml.ml_bool(ml.ml_eq(n, 0)):
                    a = ml.ml_get(c, ml.ml_colon(1, ml.ml_add(m, 1)))
                    b = 1
                    break
                Z = ml.toeplitz(ml.ml_get(col, ml.ml_colon(1, ml.ml_add(ml.ml_add(m, n), 1))), ml.ml_get(row, ml.ml_colon(1, ml.ml_add(n, 1))))
                C = ml.ml_get(Z, ml.ml_colon(ml.ml_add(m, 2), ml.ml_add(ml.ml_add(m, n), 1)), ml.ML_COLON)
                rho = ml.sum(ml.ml_gt(ml.svd(C), ts))
                if ml.ml_bool(ml.ml_eq(rho, n)):
                    break
                m = ml.ml_sub(m, ml.ml_sub(n, rho))
                n = rho
            if ml.ml_bool(ml.ml_gt(n, 0)):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, C, 0)
                U = _out_0
                S = _out_1
                V = _out_2
                b = ml.ml_get(V, ml.ML_COLON, ml.ml_add(n, 1))
                D = ml.diag(ml.ml_add(ml.abs(b), ml.sqrt(ml.eps)))
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_ctranspose(ml.ml_mtimes(C, D)))
                Q = _out_0
                R = _out_1
                b = ml.ml_mtimes(D, ml.ml_get(Q, ml.ML_COLON, ml.ml_add(n, 1)))
                b = ml.ml_mrdivide(b, ml.norm(b))
                a = ml.ml_mtimes(ml.ml_get(Z, ml.ml_colon(1, ml.ml_add(m, 1)), ml.ml_colon(1, ml.ml_add(n, 1))), b)
                lam = ml.ml_sub(ml.find(ml.ml_gt(ml.abs(b), tol), 1, 'first'), 1)
                b = ml.ml_get(b, ml.ml_colon(ml.ml_add(lam, 1), ml.ml_end(b, 0, 1)))
                a = ml.ml_get(a, ml.ml_colon(ml.ml_add(lam, 1), ml.ml_end(a, 0, 1)))
                b = ml.ml_get(b, ml.ml_colon(1, ml.find(ml.ml_gt(ml.abs(b), tol), 1, 'last')))
            a = ml.ml_get(a, ml.ml_colon(1, ml.find(ml.ml_gt(ml.abs(a), ts), 1, 'last')))
            a = ml.ml_mrdivide(a, ml.ml_get(b, 1))
            b = ml.ml_mrdivide(b, ml.ml_get(b, 1))
            mu = ml.ml_sub(ml.length(a), 1)
            nu = ml.ml_sub(ml.length(b), 1)
        r = (lambda a=a, b=b: (lambda z: ml.ml_rdivide(ml.polyval(ml.ml_get(a, ml.ml_colon(ml.ml_end(a, 0, 1), 1, ml.ml_neg(1))), z), ml.polyval(ml.ml_get(b, ml.ml_colon(ml.ml_end(b, 0, 1), 1, ml.ml_neg(1))), z))))()
        if ml.ml_bool(ml.ml_gt(_nargout, 5)):
            poles = ml.roots(ml.ml_get(b, ml.ml_colon(ml.ml_end(b, 0, 1), 1, ml.ml_neg(1))))
            t = ml.max(tol, 1e-7)
            residues = ml.ml_mrdivide(ml.ml_mtimes(t, ml.ml_sub(ml.ml_get(r, ml.ml_add(poles, t)), ml.ml_get(r, ml.ml_sub(poles, t)))), 2)
        return ml.ml_return_n(_nargout, r, a, b, mu, nu, poles, residues)
