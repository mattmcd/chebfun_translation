"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_squeeze.m via matlab-backends (NumPy)."""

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

def test_squeeze(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(10, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'))
    g = ml.squeeze(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 1)
    f = ml.squeeze(chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(x)), '@(x,y,z)cos(x)')))
    g = chebfun(ml.ml_anon((lambda x: ml.cos(x)), '@(x)cos(x)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 2)
    f = ml.squeeze(chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(y)), '@(x,y,z)cos(y)'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(2), 3, ml.ml_neg(1), 1)))
    g = chebfun(ml.ml_anon((lambda x: ml.cos(x)), '@(x)cos(x)'), ml.ml_horzcat(ml.ml_neg(2), 3))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 3)
    f = ml.squeeze(chebfun3(ml.ml_anon((lambda x, y, z: ml.sin(z)), '@(x,y,z)sin(z)'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(2), 3, ml.ml_neg(ml.pi), ml.pi)))
    g = chebfun(ml.ml_anon((lambda x: ml.sin(x)), '@(x)sin(x)'), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 4)
    f = ml.squeeze(chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(y, z))), '@(x,y,z)cos(y.*z)')))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 5)
    f = ml.squeeze(chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(x, z))), '@(x,y,z)cos(x.*z)')))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 6)
    f = ml.squeeze(chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(x, y))), '@(x,y,z)cos(x.*y)')))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 7)
    return pass_
