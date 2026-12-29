"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ultraS/multmat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def multmat(n: Any = _UNSET, f: Any = _UNSET, lambda_: Any = _UNSET) -> Any:
    M = ml.ml_empty()
    if ml.ml_bool(ml.isa(f, 'chebfun')):
        a = ml.get(f, 'coeffs')
    elif ml.ml_bool(ml.isa(f, 'bndfun')):
        a = ml.get(f, 'coeffs')
    elif ml.ml_bool(ml.isa(f, 'double')):
        a = f
    else:
        ml.error('ULTRAS:ARGIN:TYPE', 'Unrecognised 2nd argument.')
    if ml.ml_bool(ml.ml_eq(ml.numel(a), 1)):
        M = ml.ml_mtimes(a, ml.speye(n))
        return M
    if ml.ml_bool(ml.ml_lt(ml.numel(a), n)):
        a = ml.ml_vertcat(a, ml.zeros(ml.ml_sub(n, ml.numel(a)), 1))
    else:
        a = ml.ml_get(a, ml.ml_colon(1, n))
    if ml.ml_bool(ml.ml_eq(lambda_, 0)):
        a = ml.ml_mrdivide(a, 2)
        M = ultraS.sptoeplitz(ml.ml_vertcat(ml.ml_mtimes(2, ml.ml_get(a, 1)), ml.ml_get(a, ml.ml_colon(2, ml.ml_end(a, 0, 1)))), ml.ml_vertcat(ml.ml_mtimes(2, ml.ml_get(a, 1)), ml.ml_get(a, ml.ml_colon(2, ml.ml_end(a, 0, 1)))))
        H = ultraS.sphankel(ml.ml_get(a, ml.ml_colon(2, ml.ml_end(a, 0, 1))))
        sub1 = ml.ml_colon(2, ml.length(a))
        sub2 = ml.ml_colon(1, ml.ml_sub(ml.length(a), 1))
        M = ml.ml_set_cow(M, ml.ml_add(ml.ml_get(M, sub1, sub2), H), sub1, sub2)
    elif ml.ml_bool(ml.ml_eq(lambda_, 1)):
        M = ml.ml_mrdivide(ultraS.sptoeplitz(ml.ml_vertcat(ml.ml_mtimes(2, ml.ml_get(a, 1)), ml.ml_get(a, ml.ml_colon(2, ml.ml_end(a, 0, 1)))), ml.ml_vertcat(ml.ml_mtimes(2, ml.ml_get(a, 1)), ml.ml_get(a, ml.ml_colon(2, ml.ml_end(a, 0, 1))))), 2)
        sub = ml.ml_colon(1, ml.ml_sub(ml.length(a), 2))
        M = ml.ml_set_cow(M, ml.ml_sub(ml.ml_get(M, sub, sub), ultraS.sphankel(ml.ml_mrdivide(ml.ml_get(a, ml.ml_colon(3, ml.ml_end(a, 0, 1))), 2))), sub, sub)
    else:
        a = ml.ml_mtimes(ultraS.convertmat(n, 0, ml.ml_sub(lambda_, 1)), a)
        m = ml.ml_mtimes(2, n)
        M0 = ml.speye(m)
        d1 = ml.ml_rdivide(ml.ml_horzcat(1, ml.ml_colon(ml.ml_mtimes(2, lambda_), ml.ml_sub(ml.ml_add(ml.ml_mtimes(2, lambda_), m), 2))), ml.ml_horzcat(1, ml.ml_mtimes(2, ml.ml_colon(ml.ml_add(lambda_, 1), ml.ml_sub(ml.ml_add(lambda_, m), 1)))))
        d2 = ml.ml_rdivide(ml.ml_colon(1, m), ml.ml_mtimes(2, ml.ml_colon(lambda_, ml.ml_sub(ml.ml_add(lambda_, m), 1))))
        B = ml.ml_horzcat(ml.ml_ctranspose(d2), ml.zeros(m, 1), ml.ml_ctranspose(d1))
        Mx = ml.spdiags(B, ml.ml_horzcat(ml.ml_neg(1), 0, 1), m, m)
        M1 = ml.ml_mtimes(ml.ml_mtimes(2, lambda_), Mx)
        M = ml.ml_mtimes(ml.ml_get(a, 1), M0)
        M = ml.ml_add(M, ml.ml_mtimes(ml.ml_get(a, 2), M1))
        for nn in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(ml.length(a), 2))):
            M2 = ml.ml_sub(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(2, ml.ml_add(nn, lambda_)), ml.ml_add(nn, 1)), Mx), M1), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(ml.ml_add(nn, ml.ml_mtimes(2, lambda_)), 1), ml.ml_add(nn, 1)), M0))
            M = ml.ml_add(M, ml.ml_mtimes(ml.ml_get(a, ml.ml_add(nn, 2)), M2))
            M0 = M1
            M1 = M2
            if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_get(a, ml.ml_colon(ml.ml_add(nn, 3), ml.ml_end(a, 0, 1)))), ml.eps)):
                break
        M = ml.ml_get(M, ml.ml_colon(1, n), ml.ml_colon(1, n))
    return M
