"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_minus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
cheb = LazySymbol('chebfun_nd.cheb', 'cheb')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_minus(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    ff = ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)')
    gg = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(ml.ml_add(x, y), z), ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)x+y+z+x.*y.*z')
    f = chebfun3(ff)
    g = chebfun3(gg)
    FminusG = chebfun3((lambda ff=ff, gg=gg: ml.ml_anon((lambda x, y, z: ml.ml_sub(ml.ml_get(ff, x, y, z), ml.ml_get(gg, x, y, z))), '@(x,y,z)ff(x,y,z)-gg(x,y,z)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(f, g), FminusG)), tol), 1)
    dom = ml.ml_horzcat(ml.ml_neg(1), ml.pi, 0, ml.ml_mtimes(2, ml.pi), ml.ml_neg(ml.pi), ml.pi)
    f = chebfun3(ff, dom)
    g = chebfun3(gg, dom)
    FminusG = chebfun3((lambda ff=ff, gg=gg: ml.ml_anon((lambda x, y, z: ml.ml_sub(ml.ml_get(ff, x, y, z), ml.ml_get(gg, x, y, z))), '@(x,y,z)ff(x,y,z)-gg(x,y,z)'))(), dom)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(f, g), FminusG)), tol), 2)
    _out_0, _out_1, _out_2 = ml.ml_getfield(cheb, 'xyz')
    x = _out_0
    f = x
    g = ml.ml_mtimes(0.9999999, x)
    pass_ = ml.ml_set_cow(pass_, ml.ml_gt(ml.norm(ml.ml_sub(f, g)), 0), 3)
    return pass_
