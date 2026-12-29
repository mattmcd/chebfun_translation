"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/bartelsStewart.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def bartelsStewart(A: Any = _UNSET, B: Any = _UNSET, C: Any = _UNSET, D: Any = _UNSET, E: Any = _UNSET, xsplit: Any = _UNSET, ysplit: Any = _UNSET) -> Any:
    X = ml.ml_empty()
    PY = ml.ml_empty()
    SM = ml.ml_empty()
    SY = ml.ml_empty()
    Spermuted = ml.ml_empty()
    Y = ml.ml_empty()
    tol = ml.ml_eps()
    if ml.ml_bool(ml.ml_lt(ml.norm(E), ml.ml_mtimes(10, tol))):
        X = ml.zeros(ml.size(E))
        return X
    if ml.ml_bool(ysplit):
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, qzsplit, A, C)
        P = _out_0
        S = _out_1
        Q1 = _out_2
        Z1 = _out_3
        P = ml.triu(P)
        S = ml.triu(S)
    else:
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.qz, ml.full(A), ml.full(C))
        P = _out_0
        S = _out_1
        Q1 = _out_2
        Z1 = _out_3
        P = ml.triu(P)
        S = ml.triu(S)
    if ml.ml_bool(xsplit):
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, qzsplit, D, B)
        T = _out_0
        R = _out_1
        Q2 = _out_2
        Z2 = _out_3
    else:
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.qz, ml.full(D), ml.full(B))
        T = _out_0
        R = _out_1
        Q2 = _out_2
        Z2 = _out_3
    F = ml.ml_mtimes(ml.ml_mtimes(Q1, E), ml.ml_transpose(Q2))
    m = ml.size(A, 1)
    n = ml.size(B, 1)
    Y = ml.zeros(m, n)
    k = n
    PY = ml.zeros(m)
    SY = ml.zeros(m)
    while ml.ml_bool(ml.ml_gt(k, 1)):
        if ml.ml_bool(ml.ml_eq(ml.ml_get(T, k, ml.ml_sub(k, 1)), 0)):
            rhs = ml.ml_get(F, ml.ML_COLON, k)
            if ml.ml_bool(ml.ml_lt(k, n)):
                PY = ml.ml_set_cow(PY, ml.ml_mtimes(P, ml.ml_get(Y, ml.ML_COLON, ml.ml_add(k, 1))), ml.ML_COLON, ml.ml_add(k, 1))
                SY = ml.ml_set_cow(SY, ml.ml_mtimes(S, ml.ml_get(Y, ml.ML_COLON, ml.ml_add(k, 1))), ml.ML_COLON, ml.ml_add(k, 1))
                for jj in ml.ml_iter(ml.ml_colon(ml.ml_add(k, 1), n)):
                    rhs = ml.ml_sub(ml.ml_sub(rhs, ml.ml_mtimes(ml.ml_get(R, k, jj), ml.ml_get(PY, ml.ML_COLON, jj))), ml.ml_mtimes(ml.ml_get(T, k, jj), ml.ml_get(SY, ml.ML_COLON, jj)))
            Y = ml.ml_set_cow(Y, ml.ml_mldivide(ml.ml_add(ml.ml_mtimes(ml.ml_get(R, k, k), P), ml.ml_mtimes(ml.ml_get(T, k, k), S)), rhs), ml.ML_COLON, k)
            k = ml.ml_sub(k, 1)
        else:
            rhs1 = ml.ml_get(F, ml.ML_COLON, ml.ml_sub(k, 1))
            rhs2 = ml.ml_get(F, ml.ML_COLON, k)
            for jj in ml.ml_iter(ml.ml_colon(ml.ml_add(k, 1), n)):
                yj = ml.ml_get(Y, ml.ML_COLON, jj)
                rhs1 = ml.ml_sub(ml.ml_sub(rhs1, ml.ml_mtimes(ml.ml_mtimes(ml.ml_get(R, ml.ml_sub(k, 1), jj), P), yj)), ml.ml_mtimes(ml.ml_mtimes(ml.ml_get(T, ml.ml_sub(k, 1), jj), S), yj))
                rhs2 = ml.ml_sub(ml.ml_sub(rhs2, ml.ml_mtimes(ml.ml_mtimes(ml.ml_get(R, k, jj), P), yj)), ml.ml_mtimes(ml.ml_mtimes(ml.ml_get(T, k, jj), S), yj))
            SM = ml.zeros(ml.ml_mtimes(2, n))
            up = ml.ml_colon(1, n)
            down = ml.ml_colon(ml.ml_add(n, 1), ml.ml_mtimes(2, n))
            SM = ml.ml_set_cow(SM, ml.ml_add(ml.ml_mtimes(ml.ml_get(R, ml.ml_sub(k, 1), ml.ml_sub(k, 1)), P), ml.ml_mtimes(ml.ml_get(T, ml.ml_sub(k, 1), ml.ml_sub(k, 1)), S)), up, up)
            SM = ml.ml_set_cow(SM, ml.ml_add(ml.ml_mtimes(ml.ml_get(R, ml.ml_sub(k, 1), k), P), ml.ml_mtimes(ml.ml_get(T, ml.ml_sub(k, 1), k), S)), up, down)
            SM = ml.ml_set_cow(SM, ml.ml_add(ml.ml_mtimes(ml.ml_get(R, k, ml.ml_sub(k, 1)), P), ml.ml_mtimes(ml.ml_get(T, k, ml.ml_sub(k, 1)), S)), down, up)
            SM = ml.ml_set_cow(SM, ml.ml_add(ml.ml_mtimes(ml.ml_get(R, k, k), P), ml.ml_mtimes(ml.ml_get(T, k, k), S)), down, down)
            Spermuted = ml.zeros(ml.ml_mtimes(2, n))
            Spermuted = ml.ml_set_cow(Spermuted, ml.ml_get(SM, ml.ml_colon(1, n), ml.ml_colon(1, n)), ml.ml_colon(1, ml.ml_mtimes(2, n), 2), ml.ml_colon(1, ml.ml_mtimes(2, n), 2))
            Spermuted = ml.ml_set_cow(Spermuted, ml.ml_get(SM, ml.ml_colon(ml.ml_add(n, 1), ml.ml_mtimes(2, n)), ml.ml_colon(ml.ml_add(n, 1), ml.ml_mtimes(2, n))), ml.ml_colon(2, ml.ml_mtimes(2, n), 2), ml.ml_colon(2, ml.ml_mtimes(2, n), 2))
            UM = ml.ml_mldivide(Spermuted, ml.ml_vertcat(rhs1, rhs2))
            Y = ml.ml_set_cow(Y, ml.ml_get(UM, up), ml.ML_COLON, ml.ml_sub(k, 1))
            Y = ml.ml_set_cow(Y, ml.ml_get(UM, down), ml.ML_COLON, k)
            PY = ml.ml_set_cow(PY, ml.ml_mtimes(P, ml.ml_get(Y, ml.ML_COLON, k)), ml.ML_COLON, k)
            PY = ml.ml_set_cow(PY, ml.ml_mtimes(P, ml.ml_get(Y, ml.ML_COLON, ml.ml_sub(k, 1))), ml.ML_COLON, ml.ml_sub(k, 1))
            SY = ml.ml_set_cow(SY, ml.ml_mtimes(S, ml.ml_get(Y, ml.ML_COLON, k)), ml.ML_COLON, k)
            SY = ml.ml_set_cow(SY, ml.ml_mtimes(S, ml.ml_get(Y, ml.ML_COLON, ml.ml_sub(k, 1))), ml.ML_COLON, ml.ml_sub(k, 1))
            k = ml.ml_sub(k, 2)
    if ml.ml_bool(ml.ml_eq(k, 1)):
        rhs = ml.ml_get(F, ml.ML_COLON, 1)
        PY = ml.ml_set_cow(PY, ml.ml_mtimes(P, ml.ml_get(Y, ml.ML_COLON, 2)), ml.ML_COLON, 2)
        SY = ml.ml_set_cow(SY, ml.ml_mtimes(S, ml.ml_get(Y, ml.ML_COLON, 2)), ml.ML_COLON, 2)
        for jj in ml.ml_iter(ml.ml_colon(2, n)):
            rhs = ml.ml_sub(ml.ml_sub(rhs, ml.ml_mtimes(ml.ml_get(R, 1, jj), ml.ml_get(PY, ml.ML_COLON, jj))), ml.ml_mtimes(ml.ml_get(T, 1, jj), ml.ml_get(SY, ml.ML_COLON, jj)))
        Y = ml.ml_set_cow(Y, ml.ml_mldivide(ml.ml_add(ml.ml_mtimes(ml.ml_get(R, 1, 1), P), ml.ml_mtimes(ml.ml_get(T, 1, 1), S)), rhs), ml.ML_COLON, 1)
    X = ml.ml_mtimes(ml.ml_mtimes(Z1, Y), ml.ml_transpose(Z2))
    return X

def qzsplit(A: Any = _UNSET, C: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        P = ml.ml_empty()
        S = ml.ml_empty()
        Q1 = ml.ml_empty()
        Z1 = ml.ml_empty()
        A = ml.full(A)
        A1 = ml.ml_get(A, ml.ml_colon(1, ml.ml_end(A, 0, 2), 2), ml.ml_colon(1, ml.ml_end(A, 1, 2), 2))
        C = ml.full(C)
        C1 = ml.ml_get(C, ml.ml_colon(1, ml.ml_end(C, 0, 2), 2), ml.ml_colon(1, ml.ml_end(C, 1, 2), 2))
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.qz, A1, C1)
        P1 = _out_0
        S1 = _out_1
        Q1 = _out_2
        Z1 = _out_3
        A2 = ml.ml_get(A, ml.ml_colon(2, ml.ml_end(A, 0, 2), 2), ml.ml_colon(2, ml.ml_end(A, 1, 2), 2))
        C2 = ml.ml_get(C, ml.ml_colon(2, ml.ml_end(C, 0, 2), 2), ml.ml_colon(2, ml.ml_end(C, 1, 2), 2))
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.qz, A2, C2)
        P2 = _out_0
        S2 = _out_1
        Q2 = _out_2
        Z2 = _out_3
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, reform, P1, P2, S1, S2, Q1, Q2, Z1, Z2)
        P = _out_0
        S = _out_1
        Q1 = _out_2
        Z1 = _out_3
        return ml.ml_return_n(_nargout, P, S, Q1, Z1)

def reform(P1: Any = _UNSET, P2: Any = _UNSET, S1: Any = _UNSET, S2: Any = _UNSET, Q1: Any = _UNSET, Q2: Any = _UNSET, Z1: Any = _UNSET, Z2: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        P = ml.ml_empty()
        S = ml.ml_empty()
        Q = ml.ml_empty()
        Z = ml.ml_empty()
        hf1 = ml.size(P1, 1)
        n = ml.ml_sub(ml.ml_mtimes(2, hf1), 1)
        P = ml.zeros(n)
        S = ml.zeros(n)
        Q = ml.zeros(n)
        Z = ml.zeros(n)
        P = ml.ml_set_cow(P, P1, ml.ml_colon(1, hf1), ml.ml_colon(1, hf1))
        P = ml.ml_set_cow(P, P2, ml.ml_colon(ml.ml_add(hf1, 1), ml.ml_end(P, 0, 2)), ml.ml_colon(ml.ml_add(hf1, 1), ml.ml_end(P, 1, 2)))
        S = ml.ml_set_cow(S, S1, ml.ml_colon(1, hf1), ml.ml_colon(1, hf1))
        S = ml.ml_set_cow(S, S2, ml.ml_colon(ml.ml_add(hf1, 1), ml.ml_end(S, 0, 2)), ml.ml_colon(ml.ml_add(hf1, 1), ml.ml_end(S, 1, 2)))
        Q = ml.ml_set_cow(Q, Q1, ml.ml_colon(1, hf1), ml.ml_colon(1, ml.ml_end(Q, 1, 2), 2))
        Q = ml.ml_set_cow(Q, Q2, ml.ml_colon(ml.ml_add(hf1, 1), ml.ml_end(Q, 0, 2)), ml.ml_colon(2, ml.ml_end(Q, 1, 2), 2))
        Z = ml.ml_set_cow(Z, Z1, ml.ml_colon(1, ml.ml_end(Z, 0, 2), 2), ml.ml_colon(1, hf1))
        Z = ml.ml_set_cow(Z, Z2, ml.ml_colon(2, ml.ml_end(Z, 0, 2), 2), ml.ml_colon(ml.ml_add(hf1, 1), ml.ml_end(Z, 1, 2)))
        return ml.ml_return_n(_nargout, P, S, Q, Z)
