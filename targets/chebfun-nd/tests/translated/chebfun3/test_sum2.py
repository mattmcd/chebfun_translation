"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_sum2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_sum2(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e5, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    ff = 'x.^2 + 4*y - 5*z'
    dom = ml.ml_horzcat(11, 14, 7, 10, 5, 9)
    f = chebfun3(ff, dom)
    exact12 = chebfun(ml.ml_anon((lambda z: ml.ml_sub(1719, ml.ml_mtimes(45, z))), '@(z)1719-45*z'), ml.ml_get(dom, ml.ml_colon(5, 6)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('sum2', f), exact12)), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('sum2', f, ml.ml_horzcat(1, 2)), exact12)), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('sum2', f, ml.ml_horzcat(2, 1)), exact12)), tol), 3)
    exact23 = chebfun(ml.ml_anon((lambda x: ml.ml_sub(ml.ml_mtimes(12, ml.ml_power(x, 2)), 12)), '@(x)12*x.^2-12'), ml.ml_get(dom, ml.ml_colon(1, 2)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('sum2', f, ml.ml_horzcat(2, 3)), exact23)), tol), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('sum2', f, ml.ml_horzcat(3, 2)), exact23)), tol), 5)
    exact13 = chebfun(ml.ml_anon((lambda y: ml.ml_add(ml.ml_mtimes(48, y), 1464)), '@(y)48*y+1464'), ml.ml_get(dom, ml.ml_colon(3, 4)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('sum2', f, ml.ml_horzcat(1, 3)), exact13)), tol), 6)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('sum2', f, ml.ml_horzcat(3, 1)), exact13)), tol), 7)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(ml.ml_mtimes(1j, ml.ml_power(x, 2)), ml.ml_mtimes(2j, ml.ml_power(y, 2))), ml.ml_power(z, 2))), '@(x,y,z)1i*x.^2+2i*y.^2+z.^2'))
    exactZ = chebfun(ml.ml_anon((lambda z: ml.ml_add(ml.ml_mtimes(4, ml.ml_power(z, 2)), 4j)), '@(z)4*z.^2+4i'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('sum2', f), exactZ)), tol), 8)
    exactY = chebfun(ml.ml_anon((lambda y: ml.ml_add(ml.ml_mtimes(8j, ml.ml_power(y, 2)), ml.ml_mtimes(ml.ml_mrdivide(4, 3), ml.ml_add(1, 1j)))), '@(y)8i*y.^2+4/3*(1+1i)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('sum2', f, ml.ml_horzcat(1, 3)), exactY)), tol), 9)
    exactX = chebfun(ml.ml_anon((lambda x: ml.ml_add(ml.ml_mtimes(1j, ml.ml_add(ml.ml_mtimes(4, ml.ml_power(x, 2)), ml.ml_mrdivide(8, 3))), ml.ml_mrdivide(4, 3))), '@(x)1i*(4*x.^2+8/3)+4/3'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('sum2', f, ml.ml_horzcat(2, 3)), exactX)), tol), 10)
    return pass_
