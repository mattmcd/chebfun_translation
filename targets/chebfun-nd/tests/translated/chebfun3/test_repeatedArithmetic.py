"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_repeatedArithmetic.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_repeatedArithmetic(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'))
    g = chebfun3(0)
    for jj in ml.ml_iter(ml.ml_colon(1, 50)):
        g = ml.ml_add(g, f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.ml_mtimes(50, f))), ml.ml_mtimes(10, tol)), 1)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'))
    g = f
    for jj in ml.ml_iter(ml.ml_colon(1, 10)):
        g = ml.ml_times(g, f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.ml_power(f, 11))), tol), 2)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'))
    g = f
    for jj in ml.ml_iter(ml.ml_colon(1, 10)):
        g = chebfun3((lambda f=f, g=g: ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_get(g, x, y, z), ml.ml_get(f, x, y, z))), '@(x,y,z)g(x,y,z).*f(x,y,z)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.ml_power(f, 11))), tol), 3)
    g = f
    for jj in ml.ml_iter(ml.ml_colon(1, 10)):
        g = chebfun3((lambda f=f, g=g: ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_get(g, x, y, z), ml.ml_get(f, x, y, z))), '@(x,y,z)g(x,y,z).*f(x,y,z)'))(), 'fiberDim', 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.ml_power(f, 11))), tol), 4)
    g = f
    for jj in ml.ml_iter(ml.ml_colon(1, 10)):
        g = chebfun3((lambda f=f, g=g: ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_get(g, x, y, z), ml.ml_get(f, x, y, z))), '@(x,y,z)g(x,y,z).*f(x,y,z)'))(), 'fiberDim', 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.ml_power(f, 11))), tol), 5)
    g = f
    for jj in ml.ml_iter(ml.ml_colon(1, 10)):
        g = chebfun3((lambda f=f, g=g: ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_get(g, x, y, z), ml.ml_get(f, x, y, z))), '@(x,y,z)g(x,y,z).*f(x,y,z)'))(), 'fiberDim', 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.ml_power(f, 11))), tol), 6)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)sin(x.*y.*z)'))
    g = f
    for jj in ml.ml_iter(ml.ml_colon(1, 20)):
        g = ml.ml_times(g, f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.ml_power(f, 21))), tol), 7)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)sin(x.*y.*z)'))
    g = f
    for jj in ml.ml_iter(ml.ml_colon(1, 20)):
        g = chebfun3((lambda f=f, g=g: ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_get(g, x, y, z), ml.ml_get(f, x, y, z))), '@(x,y,z)g(x,y,z).*f(x,y,z)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.ml_power(f, 21))), tol), 8)
    return pass_
