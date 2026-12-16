"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_trigpade.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_trigpade(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = 1.0e-12
    p = ml.ml_dispatch('trigpade', chebfun())
    pass_ = ml.ml_set(pass_, ml.isempty(p), 1)
    f = chebfun((lambda t: ml.sin(ml.ml_mtimes(ml.pi, t))), 'trig')
    m = 1
    n = 0
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'trigpade', f, m, n)
    p = _out_0
    q = _out_1
    r = _out_2
    tt = ml.ml_add(ml.ml_neg(1), ml.ml_mtimes(2, ml.rand(100, 1)))
    pass_ = ml.ml_set(pass_, ml.ml_le(ml.length(p), ml.ml_add(ml.ml_mtimes(2, m), 1)), 2)
    pass_ = ml.ml_set(pass_, ml.ml_le(ml.length(q), ml.ml_add(ml.ml_mtimes(2, n), 1)), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_rdivide(p, q), f), ml.inf), tol), 4)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, tt), ml.ml_get(r, tt)), ml.inf), tol), 5)
    _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6 = ml.ml_call_nargout(7, ml.ml_dispatch, 'trigpade', f, m, n)
    p = _out_0
    q = _out_1
    r = _out_2
    s = _out_3
    t = _out_4
    u = _out_5
    v = _out_6
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_le(ml.length(p), ml.ml_add(ml.ml_mtimes(2, m), 1))) and ml.ml_bool(ml.ml_le(ml.length(q), ml.ml_add(ml.ml_mtimes(2, n), 1)))), 6)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_le(ml.length(s), ml.ml_add(ml.ml_mtimes(2, m), 1))) and ml.ml_bool(ml.ml_le(ml.length(t), ml.ml_add(ml.ml_mtimes(2, n), 1)))), 7)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_le(ml.length(u), ml.ml_add(ml.ml_mtimes(2, m), 1))) and ml.ml_bool(ml.ml_le(ml.length(v), ml.ml_add(ml.ml_mtimes(2, n), 1)))), 8)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_rdivide(p, q), ml.ml_add(ml.ml_rdivide(s, t), ml.ml_rdivide(u, v))), ml.inf), tol), 9)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, tt), ml.ml_get(r, tt)), ml.inf), tol), 10)
    h = ml.ml_mrdivide(1, 9)
    k = ml.ml_mrdivide(1, h)
    b = 2
    c = 1
    N = 16
    c_p = ml.ml_power(h, ml.ml_transpose(ml.ml_colon(1, N)))
    c_m = ml.ml_power(k, ml.ml_transpose(ml.ml_colon(ml.ml_neg(N), ml.ml_neg(1))))
    coeffs = ml.ml_vertcat(c_m, ml.ml_add(b, c), c_p)
    f = chebfun(coeffs, 'coeffs', 'trig')
    m = 1
    n = 2
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'trigpade', f, m, n)
    p = _out_0
    q = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(p), 3), 11)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(q), 3), 12)
    r = ml.ml_rdivide(p, q)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, r), ml.inf), tol), 13)
    f = chebfun((lambda t: ml.exp(ml.sin(ml.ml_mtimes(ml.pi, t)))), 'trig')
    m = 8
    n = 8
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'trigpade', f, m, n)
    p = _out_0
    q = _out_1
    r_h = _out_2
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.ml_rdivide(p, q)), ml.inf), tol), 14)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, tt), ml.ml_get(r_h, tt)), ml.inf), tol), 15)
    f = chebfun((lambda t: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(ml.sin(ml.ml_mrdivide(ml.ml_mtimes(ml.pi, ml.ml_sub(t, 0.8)), 2)), 2)))), 'trig')
    m = 0
    n = 1
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'trigpade', f, m, n)
    p = _out_0
    q = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(p), 1), 16)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(q), 3), 17)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.ml_rdivide(p, q)), ml.inf), tol), 18)
    f = chebfun((lambda t: ml.exp(ml.ml_add(ml.sin(ml.ml_mtimes(ml.ml_mtimes(3, ml.pi), t)), ml.cos(ml.ml_mtimes(ml.pi, t))))), 'trig')
    m = 5
    n = 15
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'trigpade', f, m, n)
    p = _out_0
    q = _out_1
    r = ml.ml_rdivide(p, q)
    pass_ = ml.ml_set(pass_, compare_coeffs(f, r, ml.ml_add(m, n), tol), 19)
    fh = (lambda x: ml.ml_add(ml.ml_times(ml.ml_mrdivide(ml.ml_add(ml.ml_neg(x), 0.7), ml.ml_add(1, 0.7)), ml.ml_lt(x, 0.7)), ml.ml_times(ml.ml_mrdivide(ml.ml_sub(x, 0.7), ml.ml_sub(1, 0.7)), ml.ml_ge(x, 0.7))))
    f = chebfun(fh, 1001, 'trig')
    m = 5
    n = 5
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'trigpade', f, m, n)
    p = _out_0
    q = _out_1
    r = ml.ml_rdivide(p, q)
    pass_ = ml.ml_set(pass_, compare_coeffs(f, r, ml.ml_add(m, n), ml.ml_mtimes(100, tol)), 20)
    pass_ = ml.ml_set(pass_, ml.ml_le(ml.length(p), ml.ml_add(ml.ml_mtimes(2, m), 1)), 21)
    pass_ = ml.ml_set(pass_, ml.ml_le(ml.length(q), ml.ml_add(ml.ml_mtimes(2, n), 1)), 22)
    m = 2
    n = 7
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'trigpade', f, m, n)
    p = _out_0
    q = _out_1
    r = ml.ml_rdivide(p, q)
    pass_ = ml.ml_set(pass_, compare_coeffs(f, r, ml.ml_add(m, n), ml.ml_mtimes(100, tol)), 23)
    pass_ = ml.ml_set(pass_, ml.ml_le(ml.length(p), ml.ml_add(ml.ml_mtimes(2, m), 1)), 24)
    pass_ = ml.ml_set(pass_, ml.ml_le(ml.length(q), ml.ml_add(ml.ml_mtimes(2, n), 1)), 25)
    N = 16
    h = ml.ml_mrdivide(1, 9)
    k = ml.ml_add(ml.ml_mrdivide(1, h), 1)
    b = 2
    c = 1
    c_p = ml.ml_power(h, ml.ml_transpose(ml.ml_colon(1, N)))
    c_m = ml.ml_power(k, ml.ml_transpose(ml.ml_colon(ml.ml_neg(N), ml.ml_neg(1))))
    c_k = ml.ml_vertcat(c_m, ml.ml_add(b, c), c_p)
    f = chebfun(c_k, 'coeffs', 'trig')
    m = 1
    n = 2
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'trigpade', f, m, n)
    p = _out_0
    q = _out_1
    r = ml.ml_rdivide(p, q)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, r), ml.inf), tol), 26)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(q), ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(n, 1)), 1)), 27)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(p), ml.ml_add(ml.ml_mtimes(2, m), 1)), 28)
    f = chebfun((lambda t: ml.ml_add(ml.ml_rdivide(1j, ml.ml_add(1, ml.ml_mtimes(25, ml.ml_power(ml.sin(ml.ml_mrdivide(ml.ml_mtimes(ml.pi, ml.ml_add(t, 0.5)), 2)), 2)))), ml.exp(ml.ml_add(ml.sin(ml.ml_mtimes(ml.ml_mtimes(3, ml.pi), t)), ml.cos(ml.ml_mtimes(ml.pi, t)))))), 'trig')
    m = 1
    n = 3
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'trigpade', f, m, n)
    p = _out_0
    q = _out_1
    r = ml.ml_rdivide(p, q)
    pass_ = ml.ml_set(pass_, compare_coeffs(f, r, ml.ml_add(m, n), tol), 29)
    m = 5
    n = 2
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'trigpade', f, m, n)
    p = _out_0
    q = _out_1
    r = ml.ml_rdivide(p, q)
    pass_ = ml.ml_set(pass_, compare_coeffs(f, r, ml.ml_add(m, n), tol), 30)
    return pass_

def compare_coeffs(f: Any = _UNSET, g: Any = _UNSET, n: Any = _UNSET, tol: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    c1 = ml.ml_getfield(f, 'coeffs')
    c2 = ml.ml_getfield(g, 'coeffs')
    l1 = ml.ml_mrdivide(ml.ml_sub(ml.length(c1), 1), 2)
    l2 = ml.ml_mrdivide(ml.ml_sub(ml.length(c2), 1), 2)
    if ml.ml_bool(ml.ml_gt(l1, l2)):
        c2 = ml.ml_vertcat(ml.zeros(ml.ml_sub(l1, l2), 1), c2, ml.zeros(ml.ml_sub(l1, l2), 1))
    else:
        c1 = ml.ml_vertcat(ml.zeros(ml.ml_sub(l2, l1), 1), c1, ml.zeros(ml.ml_sub(l2, l1), 1))
    if ml.ml_bool(ml.ml_ne(ml.length(c1), ml.length(c2))):
        ml.error('must have same length')
    l = ml.ml_mrdivide(ml.ml_add(ml.length(c1), 1), 2)
    if ml.ml_bool(ml.ml_gt(n, ml.ml_sub(l, 1))):
        out = ml.ml_lt(ml.norm(ml.ml_sub(c1, c2), ml.inf), tol)
    else:
        out = ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(c1, ml.ml_colon(ml.ml_sub(l, n), ml.ml_add(l, n))), ml.ml_get(c2, ml.ml_colon(ml.ml_sub(l, n), ml.ml_add(l, n)))), ml.inf), tol)
    return out
