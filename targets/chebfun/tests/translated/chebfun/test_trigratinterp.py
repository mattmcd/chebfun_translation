"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_trigratinterp.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')
trigratinterp = LazySymbol('chebfun_target.translated.trigratinterp', 'trigratinterp')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_trigratinterp(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    seedRNG(6178)
    tol = 1e-14
    m = 1
    n = 1
    N = ml.ml_add(m, n)
    th = ml.sort(ml.ml_add(ml.ml_neg(1), ml.ml_mtimes(2, ml.rand(ml.ml_add(ml.ml_mtimes(2, N), 1), 1))))
    fh = (lambda t: ml.tan(ml.ml_mtimes(ml.pi, t)))
    fk = ml.ml_get(fh, th)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, trigratinterp, fk, m, n, ml.ml_empty(), th, 0)
    p = _out_0
    q = _out_1
    r = _out_2
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(p), ml.ml_add(ml.ml_mtimes(2, m), 1)), 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(q), ml.ml_add(ml.ml_mtimes(2, n), 1)), 2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_rdivide(ml.ml_get(p, th), ml.ml_get(q, th)), ml.ml_get(fh, th)), ml.inf), tol), 3)
    tt = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_rdivide(ml.ml_get(p, tt), ml.ml_get(q, tt)), ml.ml_get(fh, tt)), ml.inf), ml.ml_mtimes(1e3, tol)), 4)
    N = 101
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, trigratinterp, fh, m, n, N, ml.ml_empty(), 0)
    p = _out_0
    q = _out_1
    r = _out_2
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(p), ml.ml_add(ml.ml_mtimes(2, m), 1)), 5)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(q), ml.ml_add(ml.ml_mtimes(2, n), 1)), 6)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_rdivide(ml.ml_get(p, th), ml.ml_get(q, th)), ml.ml_get(fh, th)), ml.inf), tol), 7)
    tt = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_rdivide(ml.ml_get(p, tt), ml.ml_get(q, tt)), ml.ml_get(fh, tt)), ml.inf), ml.ml_mtimes(1e3, tol)), 8)
    m = 10
    n = 15
    N = ml.ml_add(m, n)
    t = chebfun('t')
    f = ml.ml_rdivide(ml.sin(ml.ml_mtimes(ml.pi, t)), ml.cos(ml.ml_mtimes(ml.pi, t)))
    th = trigpts(ml.ml_add(ml.ml_mtimes(2, N), 1))
    fk = ml.ml_get(f, th)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, trigratinterp, fk, m, n)
    p = _out_0
    q = _out_1
    r = _out_2
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(p), 3), 9)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(q), 3), 10)
    th = trigpts(ml.ml_add(ml.ml_mtimes(2, N), 1))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_rdivide(ml.ml_get(p, th), ml.ml_get(q, th)), ml.ml_get(fh, th)), ml.inf), ml.ml_mtimes(1e3, tol)), 11)
    tt = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_rdivide(ml.ml_get(p, tt), ml.ml_get(q, tt)), ml.ml_get(fh, tt)), ml.inf), ml.ml_mtimes(1e3, tol)), 12)
    m = 5
    n = 5
    N = ml.ml_add(m, n)
    fh = (lambda t: ml.exp(ml.ml_mtimes(ml.ml_neg(4), ml.ml_power(ml.sin(ml.ml_mrdivide(ml.ml_mtimes(ml.pi, t), 2)), 2))))
    f = chebfun(fh, 'trig')
    th = ml.ml_add(ml.ml_neg(1), ml.ml_mtimes(2, ml.rand(ml.ml_add(ml.ml_mtimes(2, N), 1), 1)))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, trigratinterp, f, m, n, ml.ml_empty(), th, 0)
    p = _out_0
    q = _out_1
    r = _out_2
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(p), ml.ml_add(ml.ml_mtimes(2, m), 1)), 13)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(q), ml.ml_add(ml.ml_mtimes(2, n), 1)), 14)
    th = trigpts(ml.ml_add(ml.ml_mtimes(2, N), 1))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_rdivide(ml.ml_get(p, th), ml.ml_get(q, th)), ml.ml_get(fh, th)), ml.inf), 5e-10), 15)
    m = 10
    n = 15
    N = ml.ml_add(m, n)
    fh = (lambda t: ml.ml_rdivide(ml.cos(ml.ml_mtimes(ml.pi, t)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), t))))
    th = trigpts(ml.ml_add(ml.ml_mtimes(2, N), 1))
    fk = ml.ml_get(fh, th)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, trigratinterp, fk, m, n)
    p = _out_0
    q = _out_1
    r = _out_2
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(p), 3), 16)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(q), 5), 6)
    th = trigpts(ml.ml_add(ml.ml_mtimes(2, N), 1))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_rdivide(ml.ml_get(p, th), ml.ml_get(q, th)), ml.ml_get(fh, th)), ml.inf), ml.ml_mtimes(1e2, tol)), 17)
    tt = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_rdivide(ml.ml_get(p, tt), ml.ml_get(q, tt)), ml.ml_get(fh, tt)), ml.inf), ml.ml_mtimes(1e3, tol)), 18)
    fh = (lambda x: ml.exp(ml.sin(x)))
    a = 2
    b = ml.ml_add(2, ml.ml_mtimes(2, ml.pi))
    f = chebfun(fh, ml.ml_horzcat(a, b), 'trig')
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, trigratinterp, f, 6, 6, ml.ml_empty(), ml.ml_add(2, ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(2, ml.pi), 51), ml.ml_colon(0, 50))))
    p = _out_0
    q = _out_1
    r = _out_2
    xx = ml.linspace(a, b, 10001)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(fh, xx), ml.ml_get(r, xx)), ml.inf), ml.ml_mtimes(10, tol)), 19)
    fi = ml.ml_horzcat(2, 3, 1)
    xi = ml.ml_horzcat(ml.ml_neg(1), 0.5, 0.8)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, trigratinterp, fi, 1, 0, 3, xi)
    p = _out_0
    q = _out_1
    r = _out_2
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_rdivide(ml.ml_get(p, xi), ml.ml_get(q, xi)), fi), ml.inf), ml.ml_mtimes(10, tol)), 20)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(r, xi), fi), ml.inf), ml.ml_mtimes(10, tol)), 21)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(p), 3), 22)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(q), 1), 23)
    return pass_
