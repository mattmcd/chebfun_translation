"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/jac2cheb.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
jac2jac = LazySymbol('chebfun_target.translated.jac2jac', 'jac2jac')
leg2cheb = LazySymbol('chebfun_target.translated.leg2cheb', 'leg2cheb')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def jac2cheb(c_jac: Any = _UNSET, alpha: Any = _UNSET, beta: Any = _UNSET) -> Any:
    c_cheb = ml.ml_empty()
    N = ml.size(c_jac, 1)
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(alpha, 0)) and ml.ml_bool(ml.ml_eq(beta, 0)))):
        c_cheb = leg2cheb(c_jac)
    elif ml.ml_bool(ml.ml_le(N, 512)):
        c_cheb = jac2cheb_direct(c_jac, alpha, beta)
    else:
        c_jac = jac2jac(c_jac, alpha, beta, ml.ml_mrdivide(ml.ml_neg(1), 2), ml.ml_mrdivide(ml.ml_neg(1), 2))
        scl = ml.ml_ctranspose(ml.ml_horzcat(1, ml.cumprod(ml.ml_rdivide(ml.ml_colon(ml.ml_mrdivide(1, 2), ml.ml_sub(ml.ml_add(ml.ml_mrdivide(1, 2), N), 2)), ml.ml_colon(1, ml.ml_sub(N, 1))))))
        c_cheb = ml.ml_mtimes(ml.spdiags(scl, 0, N, N), c_jac)
    return c_cheb

def jac2cheb_direct(c_jac: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET) -> Any:
    c_cheb = ml.ml_empty()
    P = ml.ml_empty()
    N = ml.ml_sub(ml.size(c_jac, 1), 1)
    if ml.ml_bool(ml.ml_le(N, 0)):
        c_cheb = c_jac
        return c_cheb
    tech = chebtech1()
    x = tech.chebpts(ml.ml_add(N, 1))
    apb = ml.ml_add(a, b)
    aa = ml.ml_mtimes(a, a)
    bb = ml.ml_mtimes(b, b)
    P = ml.zeros(ml.ml_add(N, 1))
    P = ml.ml_set_cow(P, 1, ml.ML_COLON, 1)
    P = ml.ml_set_cow(P, ml.ml_mtimes(0.5, ml.ml_add(ml.ml_mtimes(2, ml.ml_add(a, 1)), ml.ml_mtimes(ml.ml_add(apb, 2), ml.ml_sub(x, 1)))), ml.ML_COLON, 2)
    for k in ml.ml_iter(ml.ml_colon(2, N)):
        k2 = ml.ml_mtimes(2, k)
        k2apb = ml.ml_add(k2, apb)
        q1 = ml.ml_mtimes(ml.ml_mtimes(k2, ml.ml_add(k, apb)), ml.ml_sub(k2apb, 2))
        q2 = ml.ml_mtimes(ml.ml_sub(k2apb, 1), ml.ml_sub(aa, bb))
        q3 = ml.ml_mtimes(ml.ml_mtimes(ml.ml_sub(k2apb, 2), ml.ml_sub(k2apb, 1)), k2apb)
        q4 = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.ml_sub(ml.ml_add(k, a), 1)), ml.ml_sub(ml.ml_add(k, b), 1)), k2apb)
        P = ml.ml_set_cow(P, ml.ml_mrdivide(ml.ml_sub(ml.ml_times(ml.ml_add(q2, ml.ml_mtimes(q3, x)), ml.ml_get(P, ml.ML_COLON, k)), ml.ml_mtimes(q4, ml.ml_get(P, ml.ML_COLON, ml.ml_sub(k, 1)))), q1), ml.ML_COLON, ml.ml_add(k, 1))
    v_cheb = ml.ml_mtimes(P, c_jac)
    c_cheb = tech.vals2coeffs(v_cheb)
    return c_cheb
