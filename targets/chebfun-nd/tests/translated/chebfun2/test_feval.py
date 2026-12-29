"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_feval(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, ml.ml_mrdivide(ml.pi, 6), ml.ml_mrdivide(ml.pi, 12)), ml.ml_mrdivide(ml.pi, 6))), tol), 1)
    f = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_horzcat(ml.ml_neg(1), 2, ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), ml.pi))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_get(f, 0, 0)), 1e-14), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, ml.ml_mrdivide(ml.pi, 6), ml.ml_mrdivide(ml.pi, 12)), ml.ml_mrdivide(ml.pi, 6))), tol), 3)
    f = chebfun2(ml.ml_anon((lambda x, y: y), '@(x,y)y'), ml.ml_horzcat(ml.ml_neg(1), 2, ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), ml.pi))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_get(f, 0, 0)), 1e-14), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, ml.ml_mrdivide(ml.pi, 6), ml.ml_mrdivide(ml.pi, 12)), ml.ml_mrdivide(ml.pi, 12))), tol), 5)
    f = ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(x), ml.sin(ml.ml_times(x, y)))), '@(x,y)cos(x)+sin(x.*y)')
    g = chebfun2(f)
    r = 0.126986816293506
    s = 0.632359246225410
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, r, s), ml.ml_get(g, r, s))), tol), 6)
    seedRNG(0)
    r = ml.rand(10, 1)
    s = ml.rand(10, 1)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, r, s)
    rr = _out_0
    ss = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, r, s), ml.ml_get(g, r, s))), tol), 7)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, rr, ss), ml.ml_get(g, rr, ss))), tol), 8)
    g = chebfun2(f, ml.ml_horzcat(ml.ml_mrdivide(ml.ml_neg(ml.pi), 6), ml.ml_mrdivide(ml.pi, 2), ml.ml_mrdivide(ml.ml_neg(ml.pi), 12), ml.sqrt(3)))
    r = 0.126986816293506
    s = 0.632359246225410
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, r, s), ml.ml_get(g, r, s))), tol), 9)
    r = ml.rand(10, 1)
    s = ml.rand(10, 1)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, r, s)
    rr = _out_0
    ss = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, r, s), ml.ml_get(g, r, s))), tol), 10)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, rr, ss), ml.ml_get(g, rr, ss))), ml.ml_mtimes(2, tol)), 11)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(x, ml.ml_mtimes(1j, y))), '@(x,y)x+1i*y'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, ml.ml_neg(1), ml.ml_neg(1)), ml.ml_sub(ml.ml_neg(1), 1j))), tol), 12)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, r, s), ml.ml_add(r, ml.ml_mtimes(1j, s)))), tol), 13)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, rr, ss), ml.ml_add(rr, ml.ml_mtimes(1j, ss)))), tol), 14)
    f = chebfun2(ml.ml_anon((lambda z: z), '@(z)z'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, ml.ml_sub(ml.ml_neg(1), 1j)), ml.ml_sub(ml.ml_neg(1), 1j))), tol), 15)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, ml.ml_add(r, ml.ml_mtimes(1j, s))), ml.ml_add(r, ml.ml_mtimes(1j, s)))), tol), 16)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, rr, ss), ml.ml_add(rr, ml.ml_mtimes(1j, ss)))), tol), 17)
    op = ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(ml.ml_mtimes(ml.pi, ml.ml_add(x, y))), ml.ml_times(y, ml.sin(ml.ml_mtimes(ml.pi, x))))), '@(x,y)cos(pi*(x+y))+y.*sin(pi*x)')
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.linspace(ml.ml_neg(1), 1, 1001))
    yy = _out_0
    xx = _out_1
    f = chebfun2(op)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, xx, yy), ml.ml_get(op, xx, yy))), ml.ml_mtimes(100, tol)), 18)
    n = 10
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    x = ml.ones(1, n)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x)
    xx = _out_0
    yy = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.size(ml.feval(f, 1, 1)), ml.ml_horzcat(1, 1))), 19)
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.size(ml.feval(f, ml.ml_horzcat(1, 1), ml.ml_horzcat(1, 1))), ml.ml_horzcat(1, 2))), 20)
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.size(ml.feval(f, ml.ml_vertcat(1, 1), ml.ml_vertcat(1, 1))), ml.ml_horzcat(2, 1))), 21)
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.size(ml.feval(f, ml.ml_vertcat(ml.ml_horzcat(1, 1), ml.ml_horzcat(1, 1)), ml.ml_vertcat(ml.ml_horzcat(1, 1), ml.ml_horzcat(1, 1)))), ml.ml_horzcat(2, 2))), 22)
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.size(ml.feval(f, x, x)), ml.size(x))), 23)
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.size(ml.feval(f, xx, yy)), ml.ml_horzcat(n, n))), 24)
    return pass_
