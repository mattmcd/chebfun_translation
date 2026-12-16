"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_jac2jac.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
jac2jac = LazySymbol('chebfun_target.translated.jac2jac', 'jac2jac')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_jac2jac() -> Any:
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    ind = ml.ml_empty()
    ml.rng(0)
    v = ml.randn(10, 2)
    alpha = ml.linspace(ml.ml_neg(0.99), 1.1, 5)
    beta = ml.linspace(ml.ml_neg(0.99), 1.1, 5)
    gam = ml.linspace(ml.ml_neg(0.99), 1.1, 5)
    delta = ml.linspace(ml.ml_neg(0.99), 1.1, 5)
    tol = 2e-10
    count = 1
    ind = ml.ml_empty()
    for a in ml.ml_iter(alpha):
        for b in ml.ml_iter(beta):
            for g in ml.ml_iter(gam):
                for d in ml.ml_iter(delta):
                    exact = cheb2jac_direct(jac2cheb_direct(v, a, b), g, d)
                    w = jac2jac(v, a, b, g, d)
                    err = ml.ml_set(err, ml.norm(ml.ml_sub(exact, w), ml.inf), count)
                    ind = ml.ml_set(ind, ml.ml_horzcat(a, b, g, d), count, ml.ML_COLON)
                    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(exact, w), ml.inf), tol), count)
                    count = ml.ml_add(count, 1)
    if ml.ml_bool(ml.all(pass_)):
        pass_ = 1
    else:
        pass_ = 0
    N = 513
    v = ml.randn(N, 2)
    a = 0.46
    b = ml.ml_neg(0.7)
    g = 0.56
    d = 1.54
    exact = cheb2jac_direct(jac2cheb_direct(v, a, b), g, d)
    w = jac2jac(v, a, b, g, d)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(exact, w), ml.inf), tol), 2)
    N = 513
    v = ml.randn(N, 2)
    a = ml.ml_neg(0.6)
    b = ml.ml_neg(0.4)
    g = ml.ml_neg(0.65)
    d = ml.ml_neg(0.45)
    exact = cheb2jac_direct(jac2cheb_direct(v, a, b), g, d)
    w = jac2jac(v, a, b, g, d)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(exact, w), ml.inf), ml.ml_mtimes(2, tol)), 3)
    N = 513
    v = ml.randn(N, 2)
    a = 0.1
    b = ml.ml_neg(0.4)
    g = 0.10000001
    d = ml.ml_neg(0.4)
    exact = cheb2jac_direct(jac2cheb_direct(v, a, b), g, d)
    w = jac2jac(v, a, b, g, d)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(exact, w), ml.inf), tol), 4)
    return pass_

def cheb2jac_direct(c_cheb: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET) -> Any:
    c_jac = ml.ml_empty()
    P = ml.ml_empty()
    scale = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, c_cheb)
    N = _out_0
    m = _out_1
    N = ml.ml_sub(N, 1)
    if ml.ml_bool(ml.ml_gt(N, ml.ml_mpower(2, 11))):
        ml.error('CHEBFUN:cheb2jac:arraySize', 'Maximum transform size (2048) is exceeded.')
    if ml.ml_bool(ml.ml_le(N, 0)):
        c_jac = c_cheb
        return c_jac
    f = chebtech2.coeffs2vals(ml.ml_vertcat(c_cheb, ml.zeros(N, m)))
    _out_0, _out_1 = ml.ml_call_nargout(2, ccjQuadwts, ml.ml_add(ml.ml_mtimes(2, N), 1), a, b)
    w = _out_0
    x = _out_1
    apb = ml.ml_add(a, b)
    aa = ml.ml_mtimes(a, a)
    bb = ml.ml_mtimes(b, b)
    P = ml.zeros(ml.ml_add(ml.ml_mtimes(2, N), 1), ml.ml_add(N, 1))
    P = ml.ml_set(P, 1, ml.ML_COLON, 1)
    P = ml.ml_set(P, ml.ml_mtimes(0.5, ml.ml_add(ml.ml_mtimes(2, ml.ml_add(a, 1)), ml.ml_mtimes(ml.ml_add(apb, 2), ml.ml_sub(x, 1)))), ml.ML_COLON, 2)
    for k in ml.ml_iter(ml.ml_colon(2, N)):
        k2 = ml.ml_mtimes(2, k)
        k2apb = ml.ml_add(k2, apb)
        q1 = ml.ml_mtimes(ml.ml_mtimes(k2, ml.ml_add(k, apb)), ml.ml_sub(k2apb, 2))
        q2 = ml.ml_mtimes(ml.ml_sub(k2apb, 1), ml.ml_sub(aa, bb))
        q3 = ml.ml_mtimes(ml.ml_mtimes(ml.ml_sub(k2apb, 2), ml.ml_sub(k2apb, 1)), k2apb)
        q4 = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.ml_sub(ml.ml_add(k, a), 1)), ml.ml_sub(ml.ml_add(k, b), 1)), k2apb)
        P = ml.ml_set(P, ml.ml_mrdivide(ml.ml_sub(ml.ml_times(ml.ml_add(q2, ml.ml_mtimes(q3, x)), ml.ml_get(P, ml.ML_COLON, k)), ml.ml_mtimes(q4, ml.ml_get(P, ml.ML_COLON, ml.ml_sub(k, 1)))), q1), ml.ML_COLON, ml.ml_add(k, 1))
    scale = ml.zeros(ml.ml_add(N, 1), 1)
    scale = ml.ml_set(scale, ml.beta(ml.ml_add(a, 1), ml.ml_add(b, 1)), 1)
    for n in ml.ml_iter(ml.ml_colon(0, ml.ml_sub(N, 1))):
        scale = ml.ml_set(scale, ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_mtimes(2, n), a), b), 1), ml.ml_add(ml.ml_add(n, a), 1)), ml.ml_add(ml.ml_add(n, b), 1)), ml.ml_mtimes(ml.ml_mtimes(ml.ml_add(n, 1), ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_mtimes(2, n), a), b), 3)), ml.ml_add(ml.ml_add(ml.ml_add(n, a), b), 1))), ml.ml_get(scale, ml.ml_add(n, 1))), ml.ml_add(n, 2))
    scale = ml.ml_mtimes(ml.ml_mpower(2, ml.ml_add(ml.ml_add(a, b), 1)), scale)
    c_jac = ml.bsxfun(ml.ml_times, ml.ml_mtimes(ml.ml_transpose(P), ml.bsxfun(ml.ml_times, f, ml.ml_transpose(w))), ml.ml_rdivide(1, scale))
    return c_jac

def ccjQuadwts(n: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        w = ml.ml_empty()
        x = ml.ml_empty()
        c = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(a, b)) and ml.ml_bool(ml.ml_eq(a, 0)))):
            c = ml.ml_rdivide(2, ml.ml_horzcat(1, ml.ml_sub(1, ml.ml_power(ml.ml_colon(2, ml.ml_sub(n, 1), 2), 2))))
            c = ml.ml_horzcat(c, ml.ml_get(c, ml.ml_colon(ml.floor(ml.ml_mrdivide(n, 2)), 2, ml.ml_neg(1))))
            w = ml.ifft(c)
            w = ml.ml_set(w, ml.ml_mrdivide(ml.ml_get(w, 1), 2), ml.ml_horzcat(1, n))
        elif ml.ml_bool(ml.ml_eq(a, b)):
            l = ml.ml_add(a, 0.5)
            g0 = ml.ml_mrdivide(ml.ml_mtimes(ml.gamma(ml.ml_add(l, 0.5)), ml.sqrt(ml.pi)), ml.gamma(ml.ml_add(l, 1)))
            k = ml.ml_colon(1, ml.floor(ml.ml_mrdivide(ml.ml_sub(n, 1), 2)))
            c = ml.ml_mtimes(g0, ml.ml_horzcat(1, ml.cumprod(ml.ml_rdivide(ml.ml_sub(ml.ml_sub(k, l), 1), ml.ml_add(k, l)))))
            c = ml.ml_horzcat(c, ml.ml_get(c, ml.ml_colon(ml.floor(ml.ml_mrdivide(n, 2)), 2, ml.ml_neg(1))))
            w = ml.ifft(c)
            w = ml.ml_set(w, ml.ml_mrdivide(ml.ml_get(w, 1), 2), ml.ml_horzcat(1, n))
        else:
            c = ml.ml_horzcat(1, ml.ml_mrdivide(ml.ml_sub(a, b), ml.ml_add(ml.ml_add(a, b), 2)), ml.zeros(1, ml.ml_sub(n, 2)))
            for r in ml.ml_iter(ml.ml_colon(1, n)):
                c = ml.ml_set(c, ml.ml_mrdivide(ml.ml_neg(ml.ml_add(ml.ml_mtimes(ml.ml_mtimes(2, ml.ml_sub(b, a)), ml.ml_get(c, ml.ml_add(r, 1))), ml.ml_mtimes(ml.ml_sub(ml.ml_add(ml.ml_add(a, b), 2), r), ml.ml_get(c, r)))), ml.ml_add(ml.ml_add(ml.ml_add(a, b), 2), r)), ml.ml_add(r, 2))
            c = ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mpower(2, ml.ml_add(ml.ml_add(a, b), 1)), ml.gamma(ml.ml_add(a, 1))), ml.gamma(ml.ml_add(b, 1))), ml.gamma(ml.ml_add(ml.ml_add(a, b), 2))), c)
            v = ml.ifft(ml.ml_horzcat(ml.ml_get(c, ml.ml_colon(1, n)), ml.ml_get(c, ml.ml_colon(ml.ml_sub(n, 1), 2, ml.ml_neg(1)))))
            w = ml.ml_horzcat(ml.ml_get(v, 1), ml.ml_mtimes(2, ml.ml_get(v, ml.ml_colon(2, ml.ml_sub(n, 1)))), ml.ml_get(v, n))
        if ml.ml_bool(ml.ml_gt(_nargout, 1)):
            x = chebtech2.chebpts(n)
        return ml.ml_return_n(_nargout, w, x)

def jac2cheb_direct(c_jac: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET) -> Any:
    c_cheb = ml.ml_empty()
    P = ml.ml_empty()
    N = ml.ml_sub(ml.size(c_jac, 1), 1)
    if ml.ml_bool(ml.ml_gt(N, ml.ml_mpower(2, 11))):
        ml.error('CHEBFUN:jac2cheb:arraySize', 'Maximum transform size (2048) is exceeded.')
    if ml.ml_bool(ml.ml_le(N, 0)):
        c_cheb = c_jac
        return c_cheb
    tech = chebtech1()
    x = tech.chebpts(ml.ml_add(N, 1))
    apb = ml.ml_add(a, b)
    aa = ml.ml_mtimes(a, a)
    bb = ml.ml_mtimes(b, b)
    P = ml.zeros(ml.ml_add(N, 1))
    P = ml.ml_set(P, 1, ml.ML_COLON, 1)
    P = ml.ml_set(P, ml.ml_mtimes(0.5, ml.ml_add(ml.ml_mtimes(2, ml.ml_add(a, 1)), ml.ml_mtimes(ml.ml_add(apb, 2), ml.ml_sub(x, 1)))), ml.ML_COLON, 2)
    for k in ml.ml_iter(ml.ml_colon(2, N)):
        k2 = ml.ml_mtimes(2, k)
        k2apb = ml.ml_add(k2, apb)
        q1 = ml.ml_mtimes(ml.ml_mtimes(k2, ml.ml_add(k, apb)), ml.ml_sub(k2apb, 2))
        q2 = ml.ml_mtimes(ml.ml_sub(k2apb, 1), ml.ml_sub(aa, bb))
        q3 = ml.ml_mtimes(ml.ml_mtimes(ml.ml_sub(k2apb, 2), ml.ml_sub(k2apb, 1)), k2apb)
        q4 = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.ml_sub(ml.ml_add(k, a), 1)), ml.ml_sub(ml.ml_add(k, b), 1)), k2apb)
        P = ml.ml_set(P, ml.ml_mrdivide(ml.ml_sub(ml.ml_times(ml.ml_add(q2, ml.ml_mtimes(q3, x)), ml.ml_get(P, ml.ML_COLON, k)), ml.ml_mtimes(q4, ml.ml_get(P, ml.ML_COLON, ml.ml_sub(k, 1)))), q1), ml.ML_COLON, ml.ml_add(k, 1))
    v_cheb = ml.ml_mtimes(P, c_jac)
    c_cheb = tech.vals2coeffs(v_cheb)
    return c_cheb
