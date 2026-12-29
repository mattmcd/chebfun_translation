"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_times.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_times(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'))
    h = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(2, ml.cos(ml.ml_times(ml.ml_times(x, y), z)))), '@(x,y,z)2*cos(x.*y.*z)'))
    k = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_power(ml.cos(ml.ml_times(ml.ml_times(x, y), z)), 2)), '@(x,y,z)cos(x.*y.*z).^2'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_times(f, 2), h)), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(f, 2), h)), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(2, f), h)), tol), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_times(2, f), h)), tol), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_power(f, 2), k)), tol), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_times(f, f), k)), tol), 6)
    ff = ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)')
    gg = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(ml.ml_add(x, y), z), ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)x+y+z+x.*y.*z')
    dom = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1)
    f = chebfun3(ff, dom)
    g = chebfun3(gg, dom)
    FtimesG = chebfun3((lambda ff=ff, gg=gg: ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_get(ff, x, y, z), ml.ml_get(gg, x, y, z))), '@(x,y,z)ff(x,y,z).*gg(x,y,z)'))(), dom)
    tolj = ml.ml_mtimes(ml.norm(dom, ml.inf), tol)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_times(f, g), FtimesG)), tolj), 7)
    dom = ml.ml_horzcat(ml.ml_neg(2), 2, ml.ml_neg(2), 2, ml.ml_neg(2), 2)
    f = chebfun3(ff, dom)
    g = chebfun3(gg, dom)
    FtimesG = chebfun3((lambda ff=ff, gg=gg: ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_get(ff, x, y, z), ml.ml_get(gg, x, y, z))), '@(x,y,z)ff(x,y,z).*gg(x,y,z)'))(), dom)
    tolj = ml.ml_mtimes(ml.norm(dom, ml.inf), tol)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_times(f, g), FtimesG)), tolj), 8)
    dom = ml.ml_horzcat(0, ml.pi, 0, ml.pi, ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), ml.ml_mrdivide(ml.pi, 2))
    f = chebfun3(ff, dom)
    g = chebfun3(gg, dom)
    FtimesG = chebfun3((lambda ff=ff, gg=gg: ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_get(ff, x, y, z), ml.ml_get(gg, x, y, z))), '@(x,y,z)ff(x,y,z).*gg(x,y,z)'))(), dom)
    tolj = ml.ml_mtimes(ml.norm(dom, ml.inf), tol)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_times(f, g), FtimesG)), tolj), 9)
    return pass_
