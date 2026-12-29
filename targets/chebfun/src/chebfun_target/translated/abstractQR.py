"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/abstractQR.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def abstractQR(A: Any = _UNSET, E: Any = _UNSET, myInnerProduct: Any = _UNSET, myNorm: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (A, E, myInnerProduct, myNorm, tol) if _a is not _UNSET])
        if A is not _UNSET:
            A = ml.ml_copy(A)
        if E is not _UNSET:
            E = ml.ml_copy(E)
        Q = ml.ml_empty()
        R = ml.ml_empty()
        V = ml.ml_empty()
        numCols = ml.size(A, 2)
        R = ml.zeros(numCols)
        V = A
        if ml.ml_bool(ml.ml_lt(_nargin, 5)):
            tol = ml.eps
        if ml.ml_bool(ml.ml_lt(_nargin, 4)):
            myNorm = ml.norm
        for k in ml.ml_iter(ml.ml_colon(1, numCols)):
            I = ml.ml_colon(1, ml.ml_sub(k, 1))
            J = ml.ml_colon(ml.ml_add(k, 1), numCols)
            scl = ml.max(ml.ml_get(myNorm, ml.ml_get(E, ml.ML_COLON, k)), ml.ml_get(myNorm, ml.ml_get(A, ml.ML_COLON, k)))
            ex = ml.ml_get(myInnerProduct, ml.ml_get(E, ml.ML_COLON, k), ml.ml_get(A, ml.ML_COLON, k))
            aex = ml.abs(ex)
            if ml.ml_bool(ml.ml_lt(aex, ml.ml_mtimes(tol, scl))):
                s = 1
            else:
                s = ml.ml_neg(ml.sign(ml.ml_mrdivide(ex, aex)))
            E = ml.ml_set_cow(E, ml.ml_mtimes(ml.ml_get(E, ml.ML_COLON, k), s), ml.ML_COLON, k)
            r = ml.sqrt(ml.ml_get(myInnerProduct, ml.ml_get(A, ml.ML_COLON, k), ml.ml_get(A, ml.ML_COLON, k)))
            R = ml.ml_set_cow(R, r, k, k)
            v = ml.ml_sub(ml.ml_mtimes(r, ml.ml_get(E, ml.ML_COLON, k)), ml.ml_get(A, ml.ML_COLON, k))
            for i in ml.ml_iter(I):
                ev = ml.ml_get(myInnerProduct, ml.ml_get(E, ml.ML_COLON, i), v)
                v = ml.ml_sub(v, ml.ml_mtimes(ml.ml_get(E, ml.ML_COLON, i), ev))
            nv = ml.sqrt(ml.ml_get(myInnerProduct, v, v))
            if ml.ml_bool(ml.ml_lt(nv, ml.ml_mtimes(tol, scl))):
                v = ml.ml_get(E, ml.ML_COLON, k)
            else:
                v = ml.ml_mrdivide(v, nv)
            V = ml.ml_set_cow(V, v, ml.ML_COLON, k)
            for j in ml.ml_iter(J):
                av = ml.ml_get(myInnerProduct, v, ml.ml_get(A, ml.ML_COLON, j))
                A = ml.ml_set_cow(A, ml.ml_sub(ml.ml_get(A, ml.ML_COLON, j), ml.ml_mtimes(ml.ml_mtimes(2, v), av)), ml.ML_COLON, j)
                rr = ml.ml_get(myInnerProduct, ml.ml_get(E, ml.ML_COLON, k), ml.ml_get(A, ml.ML_COLON, j))
                R = ml.ml_set_cow(R, rr, k, j)
                A = ml.ml_set_cow(A, ml.ml_sub(ml.ml_get(A, ml.ML_COLON, j), ml.ml_mtimes(ml.ml_get(E, ml.ML_COLON, k), rr)), ml.ML_COLON, j)
        Q = E
        for k in ml.ml_iter(ml.ml_colon(numCols, 1, ml.ml_neg(1))):
            for j in ml.ml_iter(ml.ml_colon(k, numCols)):
                vq = ml.ml_get(myInnerProduct, ml.ml_get(V, ml.ML_COLON, k), ml.ml_get(Q, ml.ML_COLON, j))
                Q = ml.ml_set_cow(Q, ml.ml_sub(ml.ml_get(Q, ml.ML_COLON, j), ml.ml_mtimes(2, ml.ml_mtimes(ml.ml_get(V, ml.ML_COLON, k), vq))), ml.ML_COLON, j)
        return ml.ml_return_n(_nargout, Q, R)
