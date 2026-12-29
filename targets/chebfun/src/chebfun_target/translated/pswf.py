"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/pswf.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
leg2cheb = LazySymbol('chebfun_target.translated.leg2cheb', 'leg2cheb')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def pswf(N: Any = _UNSET, c: Any = _UNSET, dom: Any = _UNSET, output_type: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (N, c, dom, output_type) if _a is not _UNSET])
        P = ml.ml_empty()
        lam = ml.ml_empty()
        L0 = ml.ml_empty()
        V = ml.ml_empty()
        W = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            dom = ml.ml_horzcat(ml.ml_neg(1), 1)
            output_type = 'chebfun'
        if ml.ml_bool(ml.ml_eq(_nargin, 3)):
            if ml.ml_bool(ml.isnumeric(dom)):
                output_type = 'chebfun'
            else:
                output_type = dom
                dom = ml.ml_horzcat(ml.ml_neg(1), 1)
        ml.assert_(ml.ml_ge(_nargin, 2), 'PSWF requires at least two input arguments.')
        ml.assert_((ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(ml.round(N), N))) and ml.ml_bool(ml.all(ml.ml_ge(N, 0))))) and ml.ml_bool(ml.isvector(N))), 'Input N must be vector of non-negative integers.')
        ml.assert_((ml.ml_bool(ml.ml_eq(ml.numel(c), 1)) and ml.ml_bool(ml.ml_gt(c, 0))), 'Input C must be a positive scalar.')
        ml.assert_((ml.ml_bool(ml.ml_eq(ml.numel(dom), 2)) and ml.ml_bool(ml.all(ml.isfinite(dom)))), 'Domain must be a finite two-vector.')
        M = ml.max(ml.ceil(ml.ml_horzcat(ml.ml_mtimes(ml.ml_mtimes(2, ml.sqrt(c)), N), ml.ml_mtimes(2, c), 20)))
        ishappy = 0
        tol = ml.eps
        count = 0
        while ml.ml_bool(ml.ml_not(ishappy)):
            j = ml.ml_transpose(ml.ml_colon(0, M))
            Asub = ml.ml_rdivide(ml.ml_times(ml.ml_mtimes(ml.ml_mpower(c, 2), j), ml.ml_sub(j, 1)), ml.ml_times(ml.ml_sub(ml.ml_mtimes(2, j), 1), ml.sqrt(ml.ml_times(ml.ml_sub(ml.ml_mtimes(2, j), 3), ml.ml_add(ml.ml_mtimes(2, j), 1)))))
            Adia = ml.ml_add(ml.ml_times(j, ml.ml_add(j, 1)), ml.ml_rdivide(ml.ml_mtimes(ml.ml_mpower(c, 2), ml.ml_sub(ml.ml_times(ml.ml_mtimes(2, j), ml.ml_add(j, 1)), 1)), ml.ml_times(ml.ml_add(ml.ml_mtimes(2, j), 3), ml.ml_sub(ml.ml_mtimes(2, j), 1))))
            Asup = ml.ml_rdivide(ml.ml_times(ml.ml_mtimes(ml.ml_mpower(c, 2), ml.ml_add(j, 2)), ml.ml_add(j, 1)), ml.ml_times(ml.ml_add(ml.ml_mtimes(2, j), 3), ml.sqrt(ml.ml_times(ml.ml_add(ml.ml_mtimes(2, j), 5), ml.ml_add(ml.ml_mtimes(2, j), 1)))))
            A = ml.ml_add(ml.ml_add(ml.diag(ml.ml_get(Asub, ml.ml_colon(3, ml.ml_end(Asub, 0, 1))), ml.ml_neg(2)), ml.diag(Adia, 0)), ml.diag(ml.ml_get(Asup, ml.ml_colon(1, ml.ml_sub(ml.ml_end(Asup, 0, 1), 2))), 2))
            Ae = ml.ml_get(A, ml.ml_colon(1, ml.ml_end(A, 0, 2), 2), ml.ml_colon(1, ml.ml_end(A, 1, 2), 2))
            Ao = ml.ml_get(A, ml.ml_colon(2, ml.ml_end(A, 0, 2), 2), ml.ml_colon(2, ml.ml_end(A, 1, 2), 2))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.eig, Ae)
            Ve = _out_0
            De = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, ml.diag(De), 'ascend')
            lame = _out_0
            idx = _out_1
            Ve = ml.ml_get(Ve, ml.ML_COLON, idx)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.eig, Ao)
            Vo = _out_0
            Do = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, ml.diag(Do), 'ascend')
            lamo = _out_0
            idx = _out_1
            Vo = ml.ml_get(Vo, ml.ML_COLON, idx)
            V = ml.zeros(ml.ml_add(M, 1), ml.ml_add(M, 1))
            V = ml.ml_set_cow(V, Ve, ml.ml_colon(1, ml.ml_end(V, 0, 2), 2), ml.ml_colon(1, ml.ml_end(V, 1, 2), 2))
            V = ml.ml_set_cow(V, Vo, ml.ml_colon(2, ml.ml_end(V, 0, 2), 2), ml.ml_colon(2, ml.ml_end(V, 1, 2), 2))
            lam = ml.zeros(ml.ml_add(M, 1), 1)
            lam = ml.ml_set_cow(lam, lame, ml.ml_colon(1, ml.ml_end(lam, 0, 1), 2))
            lam = ml.ml_set_cow(lam, lamo, ml.ml_colon(2, ml.ml_end(lam, 0, 1), 2))
            ishappy = ml.ml_lt(ml.ml_mrdivide(ml.sum(ml.abs(ml.ml_get(V, ml.ml_colon(ml.ml_sub(ml.ml_end(V, 0, 2), 3), ml.ml_end(V, 0, 2)), ml.ml_add(N, 1)))), ml.ml_mtimes(2, ml.length(N))), tol)
            if ml.ml_bool(ml.ml_not(ishappy)):
                M = ml.ml_mtimes(2, M)
            count = ml.ml_add(count, 1)
            if ml.ml_bool(ml.ml_gt(count, 10)):
                break
        V = ml.bsxfun(ml.ml_times, ml.ml_get(V, ml.ML_COLON, ml.ml_add(N, 1)), ml.sqrt(ml.ml_add(ml.ml_ctranspose(ml.ml_colon(0, M)), ml.ml_mrdivide(1, 2))))
        lam = ml.ml_get(lam, ml.ml_add(N, 1))
        M = ml.max(ml.abs(V), ml.ml_empty(), 2)
        idx = ml.find(ml.ml_gt(M, ml.eps), 1, 'last')
        V = ml.ml_get(V, ml.ml_colon(1, idx), ml.ML_COLON)
        V = ml.ml_times(ml.ml_rdivide(1, ml.sqrt(ml.ml_add(N, 0.5))), V)
        m = ml.ml_colon(0, ml.ml_mrdivide(ml.ml_sub(idx, 1), 2))
        idx = ml.ml_not(ml.mod(N, 2))
        if ml.ml_bool(ml.any(idx)):
            L0 = ml.ml_rdivide(ml.ml_power(ml.ml_neg(1), m), ml.ml_times(ml.beta(m, 0.5), m))
            L0 = ml.ml_set_cow(L0, 1, 1)
            V0 = ml.ml_mtimes(L0, ml.ml_get(V, ml.ml_colon(1, ml.ml_end(V, 0, 2), 2), idx))
            currentSign = ml.sign(V0)
            desiredSign = ml.ml_sub(1, ml.mod(ml.ml_get(N, idx), 4))
            scl = ml.ml_times(currentSign, desiredSign)
            V = ml.ml_set_cow(V, ml.ml_times(scl, ml.ml_get(V, ml.ML_COLON, idx)), ml.ML_COLON, idx)
        if ml.ml_bool(ml.ml_not(ml.all(idx))):
            Lp0 = ml.ml_rdivide(ml.ml_mtimes(2, ml.ml_power(ml.ml_neg(1), m)), ml.beta(ml.ml_add(m, 1), 0.5))
            Lp0 = ml.ml_get(Lp0, ml.ml_colon(1, ml.length(ml.ml_get(V, ml.ml_colon(2, ml.ml_end(V, 0, 2), 2), 1))))
            Vp0 = ml.ml_mtimes(Lp0, ml.ml_get(V, ml.ml_colon(2, ml.ml_end(V, 0, 2), 2), ml.ml_not(idx)))
            currentSign = ml.sign(Vp0)
            desiredSign = ml.ml_sub(1, ml.mod(ml.ml_sub(ml.ml_get(N, ml.ml_not(idx)), 1), 4))
            scl = ml.ml_times(currentSign, desiredSign)
            V = ml.ml_set_cow(V, ml.ml_times(scl, ml.ml_get(V, ml.ML_COLON, ml.ml_not(idx))), ml.ML_COLON, ml.ml_not(idx))
        if ml.ml_bool(ml.strcmpi(output_type, 'coeffs')):
            P = V
            return ml.ml_return_n(_nargout, P, lam)
        W = leg2cheb(V)
        idx = ml.logical(ml.mod(N, 2))
        W = ml.ml_set_cow(W, 0, ml.ml_colon(1, ml.ml_end(W, 0, 2), 2), idx)
        W = ml.ml_set_cow(W, 0, ml.ml_colon(2, ml.ml_end(W, 0, 2), 2), ml.ml_not(idx))
        P = chebfun(W, dom, 'coeffs')
        return ml.ml_return_n(_nargout, P, lam)
