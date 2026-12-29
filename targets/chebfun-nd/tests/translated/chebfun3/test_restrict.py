"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_restrict.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_restrict(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    ref = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    ff = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.exp(ml.ml_add(ml.ml_mrdivide(x, 2), y)), ml.cos(ml.ml_add(x, ml.ml_power(z, 2))))), '@(x,y,z)exp(x/2+y)+cos(x+z.^2)')
    dom = ml.ml_horzcat(ml.ml_neg(3), ml.ml_neg(2), ml.ml_neg(1), 1, 2, 3)
    f = chebfun3(ff, dom)
    val = ml.ml_cell_get(f, ml.ml_neg(2.5), ml.ml_neg(2.5), 0, 0, 2.5, 2.5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(val, ml.ml_get(ff, ml.ml_neg(2.5), 0, 2.5))), tol), 1)
    f1D = ml.ml_cell_get(f, ml.ml_get(dom, 1), ml.ml_get(dom, 2), 0, 0, 2.5, 2.5)
    exact = chebfun((lambda ff=ff: ml.ml_anon((lambda x: ml.ml_get(ff, x, 0, 2.5)), '@(x)ff(x,0,2.5)'))(), ml.ml_get(dom, ml.ml_colon(1, 2)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f1D, exact)), tol), 2)
    f1D = ml.ml_cell_get(f, ml.ml_get(dom, 1), ml.ml_get(dom, 1), ml.ml_get(dom, 3), ml.ml_get(dom, 4), ml.ml_get(dom, 5), ml.ml_get(dom, 5))
    exact = chebfun((lambda dom=dom, ff=ff: ml.ml_anon((lambda y: ml.ml_get(ff, ml.ml_get(dom, 1), y, ml.ml_get(dom, 5))), '@(y)ff(dom(1),y,dom(5))'))(), ml.ml_get(dom, ml.ml_colon(3, 4)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f1D, exact)), tol), 3)
    f1D = ml.ml_cell_get(f, ml.ml_get(dom, 1), ml.ml_get(dom, 1), ml.ml_get(dom, 3), ml.ml_get(dom, 3), ml.ml_get(dom, 5), ml.ml_get(dom, 6))
    exact = chebfun((lambda dom=dom, ff=ff: ml.ml_anon((lambda z: ml.ml_get(ff, ml.ml_get(dom, 1), ml.ml_get(dom, 3), z)), '@(z)ff(dom(1),dom(3),z)'))(), ml.ml_get(dom, ml.ml_colon(5, 6)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f1D, exact)), tol), 4)
    f2D = ml.ml_cell_get(f, ml.ml_get(dom, 1), ml.ml_get(dom, 1), ml.ml_get(dom, 3), ml.ml_get(dom, 4), ml.ml_get(dom, 5), ml.ml_get(dom, 6))
    exact = chebfun2((lambda dom=dom, ff=ff: ml.ml_anon((lambda y, z: ml.ml_get(ff, ml.ml_get(dom, 1), y, z)), '@(y,z)ff(dom(1),y,z)'))(), ml.ml_get(dom, ml.ml_colon(3, 6)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f2D, exact)), tol), 5)
    f2D = ml.ml_cell_get(f, ml.ml_get(dom, 1), ml.ml_get(dom, 2), ml.ml_get(dom, 3), ml.ml_get(dom, 3), ml.ml_get(dom, 5), ml.ml_get(dom, 6))
    exact = chebfun2((lambda dom=dom, ff=ff: ml.ml_anon((lambda x, z: ml.ml_get(ff, x, ml.ml_get(dom, 3), z)), '@(x,z)ff(x,dom(3),z)'))(), ml.ml_horzcat(ml.ml_get(dom, ml.ml_colon(1, 2)), ml.ml_get(dom, ml.ml_colon(5, 6))))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f2D, exact)), tol), 6)
    f2D = ml.ml_cell_get(f, ml.ml_get(dom, 1), ml.ml_get(dom, 2), ml.ml_get(dom, 3), ml.ml_get(dom, 4), ml.ml_get(dom, 5), ml.ml_get(dom, 5))
    exact = chebfun2((lambda dom=dom, ff=ff: ml.ml_anon((lambda x, y: ml.ml_get(ff, x, y, ml.ml_get(dom, 5))), '@(x,y)ff(x,y,dom(5))'))(), ml.ml_get(dom, ml.ml_colon(1, 4)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f2D, exact)), tol), 7)
    newDom = ml.ml_horzcat(ml.ml_neg(2.75), ml.ml_neg(2.25), ml.ml_neg(0.5), 0.5, 2.25, 2.75)
    g = ml.ml_cell_get(f, ml.ml_get(newDom, 1), ml.ml_get(newDom, 2), ml.ml_get(newDom, 3), ml.ml_get(newDom, 4), ml.ml_get(newDom, 5), ml.ml_get(newDom, 6))
    exact = chebfun3((lambda ff=ff: ml.ml_anon((lambda x, y, z: ml.ml_get(ff, x, y, z)), '@(x,y,z)ff(x,y,z)'))(), newDom)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 8)
    newDom = ml.ml_mrdivide(dom, 2)
    try:
        g = ml.ml_cell_get(f, ml.ml_get(newDom, 1), ml.ml_get(newDom, 2), ml.ml_get(newDom, 3), ml.ml_get(newDom, 4), ml.ml_get(newDom, 5), ml.ml_get(newDom, 6))
        pass_ = ml.ml_set_cow(pass_, 0, 9)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, 1, 9)
    ref = ml.ml_setfield(ref, 'type', '{}')
    ref = ml.ml_setfield(ref, 'subs', ml.ml_cell((ml.ml_neg(2.5), ml.ml_neg(2.5), 0, 0, 2.5, 2.5)))
    val = ml.subsref(f, ref)
    exact = ml.ml_get(ff, ml.ml_neg(2.5), 0, 2.5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(val, exact)), tol), 10)
    return pass_
