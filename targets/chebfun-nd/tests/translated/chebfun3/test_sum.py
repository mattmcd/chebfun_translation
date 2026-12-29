"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_sum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_sum(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    ff = 'x.^2 + 4*y - 5*z'
    dom = ml.ml_horzcat(11, 14, 7, 10, 5, 9)
    f = chebfun3(ff, dom)
    exact1 = chebfun2(ml.ml_anon((lambda y, z: ml.ml_add(ml.ml_sub(ml.ml_mtimes(12, y), ml.ml_mtimes(15, z)), 471)), '@(y,z)12*y-15*z+471'), ml.ml_get(dom, ml.ml_colon(3, 6)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sum(f), exact1)), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sum(f, ml.ml_array(1)), exact1)), tol), 2)
    exact2 = chebfun2(ml.ml_anon((lambda x, z: ml.ml_add(ml.ml_sub(ml.ml_mtimes(3, ml.ml_power(x, 2)), ml.ml_mtimes(15, z)), 102)), '@(x,z)3*x.^2-15*z+102'), ml.ml_horzcat(ml.ml_get(dom, ml.ml_colon(1, 2)), ml.ml_get(dom, ml.ml_colon(5, 6))))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sum(f, ml.ml_array(2)), exact2)), tol), 3)
    exact3 = chebfun2(ml.ml_anon((lambda x, y: ml.ml_sub(ml.ml_add(ml.ml_mtimes(4, ml.ml_power(x, 2)), ml.ml_mtimes(16, y)), 140)), '@(x,y)4*x.^2+16*y-140'), ml.ml_get(dom, ml.ml_colon(1, 4)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sum(f, ml.ml_array(3)), exact3)), tol), 4)
    dom = ml.ml_horzcat(ml.ml_neg(2), 3, ml.ml_neg(2), 2, ml.ml_neg(5), ml.ml_neg(3))
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(y), ml.sin(z))), '@(x,y,z)cos(y)+sin(z)'), dom)
    g = ml.sum(f)
    exact = chebfun2((lambda dom=dom: ml.ml_anon((lambda y, z: ml.ml_times(ml.diff(ml.ml_get(dom, ml.ml_colon(1, 2))), ml.ml_add(ml.cos(y), ml.sin(z)))), '@(y,z)diff(dom(1:2)).*(cos(y)+sin(z))'))(), ml.ml_get(dom, ml.ml_colon(3, 6)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 5)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(x), ml.sin(z))), '@(x,y,z)cos(x)+sin(z)'), dom)
    g = ml.sum(f)
    exact = chebfun2(ml.ml_anon((lambda y, z: ml.ml_add(ml.ml_add(ml.sin(3), ml.sin(2)), ml.ml_times(5, ml.sin(z)))), '@(y,z)sin(3)+sin(2)+5.*sin(z)'), ml.ml_get(dom, ml.ml_colon(3, 6)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 6)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(x), ml.sin(y))), '@(x,y,z)cos(x)+sin(y)'), dom)
    g = ml.sum(f)
    exact = chebfun2(ml.ml_anon((lambda y, z: ml.ml_add(ml.ml_add(ml.sin(3), ml.sin(2)), ml.ml_times(5, ml.sin(y)))), '@(y,z)sin(3)+sin(2)+5.*sin(y)'), ml.ml_get(dom, ml.ml_colon(3, 6)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 7)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(y), ml.sin(z))), '@(x,y,z)cos(y)+sin(z)'), dom)
    g = ml.sum(f, 2)
    exact = chebfun2(ml.ml_anon((lambda x, z: ml.ml_add(ml.ml_mtimes(2, ml.sin(2)), ml.ml_times(4, ml.sin(z)))), '@(x,z)2*sin(2)+4.*sin(z)'), ml.ml_horzcat(ml.ml_get(dom, ml.ml_colon(1, 2)), ml.ml_get(dom, ml.ml_colon(5, 6))))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 8)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(x), ml.sin(z))), '@(x,y,z)cos(x)+sin(z)'), dom)
    g = ml.sum(f, 2)
    exact = chebfun2((lambda dom=dom: ml.ml_anon((lambda x, z: ml.ml_times(ml.diff(ml.ml_get(dom, ml.ml_colon(3, 4))), ml.ml_add(ml.cos(x), ml.sin(z)))), '@(x,z)diff(dom(3:4)).*(cos(x)+sin(z))'))(), ml.ml_horzcat(ml.ml_get(dom, ml.ml_colon(1, 2)), ml.ml_get(dom, ml.ml_colon(5, 6))))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 9)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(x), ml.sin(y))), '@(x,y,z)cos(x)+sin(y)'), dom)
    g = ml.sum(f, 2)
    exact = chebfun2(ml.ml_anon((lambda x, z: ml.ml_mtimes(4, ml.cos(x))), '@(x,z)4*cos(x)'), ml.ml_horzcat(ml.ml_get(dom, ml.ml_colon(1, 2)), ml.ml_get(dom, ml.ml_colon(5, 6))))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 10)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(y), ml.sin(z))), '@(x,y,z)cos(y)+sin(z)'), dom)
    g = ml.sum(f, 3)
    exact = chebfun2(ml.ml_anon((lambda x, y: ml.ml_sub(ml.ml_add(ml.ml_mtimes(2, ml.cos(y)), ml.cos(5)), ml.cos(3))), '@(x,y)2*cos(y)+cos(5)-cos(3)'), ml.ml_get(dom, ml.ml_colon(1, 4)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 11)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(x), ml.sin(z))), '@(x,y,z)cos(x)+sin(z)'), dom)
    g = ml.sum(f, 3)
    exact = chebfun2(ml.ml_anon((lambda x, y: ml.ml_sub(ml.ml_add(ml.ml_mtimes(2, ml.cos(x)), ml.cos(5)), ml.cos(3))), '@(x,y)2*cos(x)+cos(5)-cos(3)'), ml.ml_get(dom, ml.ml_colon(1, 4)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 12)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(x), ml.sin(y))), '@(x,y,z)cos(x)+sin(y)'), dom)
    g = ml.sum(f, 3)
    exact = chebfun2((lambda dom=dom: ml.ml_anon((lambda x, y: ml.ml_mtimes(ml.diff(ml.ml_get(dom, ml.ml_colon(5, 6))), ml.ml_add(ml.cos(x), ml.sin(y)))), '@(x,y)diff(dom(5:6))*(cos(x)+sin(y))'))(), ml.ml_get(dom, ml.ml_colon(1, 4)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 13)
    return pass_
