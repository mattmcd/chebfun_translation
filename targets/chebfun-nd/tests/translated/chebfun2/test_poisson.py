"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_poisson.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_poisson(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    v = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_times(ml.ml_sub(1, ml.ml_power(x, 2)), ml.ml_sub(1, ml.ml_power(y, 2))), ml.cos(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x), y)))), '@(x,y)(1-x.^2).*(1-y.^2).*cos(2*pi*x.*y)'))
    f = ml.ml_dispatch('lap', v)
    u = chebfun2.poisson(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, v)), tol), 1)
    v = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x), y))), '@(x,y)cos(2*pi*x.*y)'))
    f = ml.ml_dispatch('lap', v)
    u = chebfun2.poisson(f, v)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, v)), tol), 2)
    m = 101
    n = 101
    v = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_times(ml.ml_sub(1, ml.ml_power(x, 2)), ml.ml_sub(1, ml.ml_power(y, 2))), ml.cos(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x), y)))), '@(x,y)(1-x.^2).*(1-y.^2).*cos(2*pi*x.*y)'))
    f = ml.ml_dispatch('lap', v)
    u = chebfun2.poisson(f, 0, m, n)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, v)), tol), 3)
    m = 87
    n = 101
    v = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_times(ml.ml_sub(1, ml.ml_power(x, 2)), ml.ml_sub(1, ml.ml_power(y, 2))), ml.cos(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x), y)))), '@(x,y)(1-x.^2).*(1-y.^2).*cos(2*pi*x.*y)'))
    f = ml.ml_dispatch('lap', v)
    u = chebfun2.poisson(f, 0, m, n)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, v)), tol), 4)
    m = 99
    n = 101
    a = ml.ml_neg(3)
    b = 1
    c = 4
    d = 4.2
    v = chebfun2((lambda a=a, b=b, c=c, d=d: ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_sub(x, a), ml.ml_sub(x, b)), ml.ml_sub(y, c)), ml.ml_sub(y, d)), ml.cos(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x), y)))), '@(x,y)(x-a).*(x-b).*(y-c).*(y-d).*cos(2*pi*x.*y)'))(), ml.ml_horzcat(a, b, c, d))
    f = ml.ml_dispatch('lap', v)
    u = chebfun2.poisson(f, 0, m, n)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, v)), tol), 5)
    m = 99
    n = 101
    a = ml.ml_neg(3)
    b = 1
    c = 4
    d = 4.2
    v = chebfun2((lambda a=a, b=b, c=c, d=d: ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_sub(x, a), ml.ml_sub(x, b)), ml.ml_sub(y, c)), ml.ml_sub(y, d)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), ml.ml_add(x, y)))), 1)), '@(x,y)(x-a).*(x-b).*(y-c).*(y-d).*cos(2*pi*(x+y))+1'))(), ml.ml_horzcat(a, b, c, d))
    f = ml.ml_dispatch('lap', v)
    u = chebfun2.poisson(f, 1, m, n)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, v)), tol), 6)
    m = 201
    n = 201
    a = ml.ml_neg(3)
    b = 1
    c = 4
    d = 4.2
    p = ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_times(x, y), ml.cos(ml.ml_times(ml.ml_mtimes(3, ml.ml_power(x, 2)), ml.ml_sub(y, 0.2))))), '@(x,y)x.*y+cos(3*x.^2.*(y-.2))')
    v = chebfun2(p, ml.ml_horzcat(a, b, c, d))
    f = ml.ml_dispatch('lap', v)
    u = chebfun2.poisson(f, p, m, n)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, v)), tol), 7)
    m = 201
    n = 202
    a = ml.ml_neg(3)
    b = 1
    c = 4
    d = 4.2
    p = ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_times(x, y), ml.cos(ml.ml_times(ml.ml_mtimes(3, ml.ml_power(x, 2)), ml.ml_sub(y, 0.2))))), '@(x,y)x.*y+cos(3*x.^2.*(y-.2))')
    v = chebfun2(p, ml.ml_horzcat(a, b, c, d))
    f = ml.ml_dispatch('lap', v)
    u = chebfun2.poisson(f, v, m, n)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, v)), tol), 8)
    u1 = chebfun2.poisson(f, v)
    u2 = chebfun2.poisson(f, v, n)
    u3 = chebfun2.poisson(f, v, m, n)
    u4 = chebfun2.poisson(f, v, n, 'adi')
    u5 = chebfun2.poisson(f, v, n, 'fadi')
    u6 = chebfun2.poisson(f, v, m, n, 'adi')
    u7 = chebfun2.poisson(f, v, m, n, 'fadi')
    u8 = chebfun2.poisson(f, v, m, n, 'bartelsStewart')
    pass_ = ml.ml_set_cow(pass_, ml.ml_and(ml.ml_and(ml.ml_and(ml.ml_and(ml.ml_and(ml.ml_and(ml.ml_lt(ml.norm(ml.ml_sub(u1, u2)), tol), ml.ml_lt(ml.norm(ml.ml_sub(u2, u3)), tol)), ml.ml_lt(ml.norm(ml.ml_sub(u3, u4)), tol)), ml.ml_lt(ml.norm(ml.ml_sub(u4, u5)), tol)), ml.ml_lt(ml.norm(ml.ml_sub(u5, u6)), tol)), ml.ml_lt(ml.norm(ml.ml_sub(u6, u7)), tol)), ml.ml_lt(ml.norm(ml.ml_sub(u7, u8)), tol)), 9)
    return pass_
