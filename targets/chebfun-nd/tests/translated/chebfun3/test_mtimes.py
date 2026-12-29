"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_mtimes.m via matlab-backends (NumPy)."""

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

def test_mtimes(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    fDom = ml.ml_horzcat(ml.ml_neg(1), 1, 0, 2, ml.ml_neg(4), ml.ml_neg(2))
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(x, ml.cos(ml.ml_add(y, ml.ml_mtimes(2, z))))), '@(x,y,z)x+cos(y+2*z)'), fDom)
    c = 10
    h = ml.ml_mtimes(f, c)
    hExact = chebfun3((lambda c=c: ml.ml_anon((lambda x, y, z: ml.ml_times(c, ml.ml_add(x, ml.cos(ml.ml_add(y, ml.ml_mtimes(2, z)))))), '@(x,y,z)c.*(x+cos(y+2*z))'))(), fDom)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(hExact, h)), tol), 1)
    g1D = chebfun(ml.ml_anon((lambda x: ml.ml_add(ml.ml_mtimes(2, x), 3)), '@(x)2*x+3'))
    h = ml.ml_mtimes(f, g1D)
    hExact = chebfun2(ml.ml_anon((lambda y, z: ml.ml_add(ml.ml_mrdivide(4, 3), ml.ml_mtimes(6, ml.cos(ml.ml_add(y, ml.ml_mtimes(2, z)))))), '@(y,z)4/3+6*cos(y+2*z)'), ml.ml_get(fDom, ml.ml_colon(3, 6)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(hExact, h)), tol), 2)
    gDom = ml.ml_horzcat(ml.ml_neg(1), 1, 3, 5)
    g2D = chebfun2(ml.ml_anon((lambda x, t: ml.ml_add(x, t)), '@(x,t)x+t'), gDom)
    h = ml.ml_mtimes(f, g2D)
    hExact = chebfun3(ml.ml_anon((lambda t, y, z: ml.ml_add(ml.ml_mrdivide(2, 3), ml.ml_times(ml.ml_mtimes(2, t), ml.cos(ml.ml_add(y, ml.ml_mtimes(2, z)))))), '@(t,y,z)2/3+2*t.*cos(y+2*z)'), ml.ml_horzcat(ml.ml_get(gDom, ml.ml_colon(3, 4)), ml.ml_get(fDom, ml.ml_colon(3, 6))))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(hExact, h)), tol), 3)
    g3D = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(x, y), z)), '@(x,y,z)x+y+z'))
    try:
        h = ml.ml_mtimes(f, g3D)
        pass_ = ml.ml_set_cow(pass_, ml.false, 4)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.true, 4)
    return pass_
