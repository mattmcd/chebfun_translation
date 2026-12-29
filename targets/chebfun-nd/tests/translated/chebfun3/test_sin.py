"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_sin.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_sin(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_add(ml.ml_add(x, y), z))), '@(x,y,z)sin(x+y+z)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, 0.1, 0.2, 0.3), ml.sin(0.6))), tol), 1)
    f2 = ml.sin(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f2, 0.2, 0.2, 0.2), ml.sin(ml.sin(0.6)))), tol), 2)
    f2 = chebfun3((lambda f=f: ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_get(f, x, y, z))), '@(x,y,z)sin(f(x,y,z))'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f2, 0.2, 0.2, 0.2), ml.sin(ml.sin(0.6)))), tol), 3)
    f2 = chebfun3((lambda f=f: ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_get(f, x, y, z))), '@(x,y,z)sin(f(x,y,z))'))(), 'fiberDim', 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f2, 0.2, 0.2, 0.2), ml.sin(ml.sin(0.6)))), tol), 4)
    f2 = chebfun3((lambda f=f: ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_get(f, x, y, z))), '@(x,y,z)sin(f(x,y,z))'))(), 'fiberDim', 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f2, 0.2, 0.2, 0.2), ml.sin(ml.sin(0.6)))), tol), 5)
    f2 = chebfun3((lambda f=f: ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_get(f, x, y, z))), '@(x,y,z)sin(f(x,y,z))'))(), 'fiberDim', 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f2, 0.2, 0.2, 0.2), ml.sin(ml.sin(0.6)))), tol), 6)
    d = ml.ml_horzcat(1, 3, 1, 3, 1, 3)
    x = chebfun3(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), d)
    y = chebfun3(ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'), d)
    z = chebfun3(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'), d)
    f3 = ml.sin(ml.ml_add(ml.ml_add(ml.ml_mtimes(2, x), ml.ml_mtimes(3, y)), z))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f3, 1, 2, 3), ml.sin(11))), tol), 7)
    f4 = chebfun3(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_add(ml.ml_mtimes(2, x), ml.ml_mtimes(3, y)))), '@(x,y,z)sin(2*x+3*y)'), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, ml.ml_neg(ml.pi), ml.pi, ml.ml_neg(ml.pi), ml.pi), 'trig')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sin(ml.ml_get(f4, 1, 1, 1)), ml.sin(ml.sin(5)))), tol), 8)
    ep = 1e-8
    tol2 = ml.ml_mtimes(1e2, ep)
    f5 = chebfun3(ml.ml_anon((lambda x, y, z: ml.exp(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)exp(x.*y.*z)'), 'eps', ep)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sin(ml.ml_get(f5, 0.5, 0.5, 0.5)), ml.sin(ml.exp(0.125)))), tol2), 9)
    return pass_
