"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3v/test_laplacian.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_laplacian(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    F = chebfun3v(ml.ml_anon((lambda x, y, z: ml.cos(x)), '@(x,y,z)cos(x)'), ml.ml_anon((lambda x, y, z: ml.sin(y)), '@(x,y,z)sin(y)'), ml.ml_anon((lambda x, y, z: ml.exp(z)), '@(x,y,z)exp(z)'))
    lapF = ml.ml_dispatch('laplacian', F)
    lapF1 = ml.ml_add(ml.ml_add(ml.diff(ml.ml_get(F, 1), 2, 1), ml.diff(ml.ml_get(F, 1), 2, 2)), ml.diff(ml.ml_get(F, 1), 2, 3))
    lapF2 = ml.ml_add(ml.ml_add(ml.diff(ml.ml_get(F, 2), 2, 1), ml.diff(ml.ml_get(F, 2), 2, 2)), ml.diff(ml.ml_get(F, 2), 2, 3))
    lapF3 = ml.ml_add(ml.ml_add(ml.diff(ml.ml_get(F, 3), 2, 1), ml.diff(ml.ml_get(F, 3), 2, 2)), ml.diff(ml.ml_get(F, 3), 2, 3))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(lapF1, ml.ml_get(lapF, 1))), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(lapF2, ml.ml_get(lapF, 2))), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(lapF3, ml.ml_get(lapF, 3))), tol), 3)
    F = chebfun3v(ml.ml_anon((lambda x, y, z: ml.cos(x)), '@(x,y,z)cos(x)'), ml.ml_anon((lambda x, y, z: ml.sin(y)), '@(x,y,z)sin(y)'), ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_times(x, y), ml.ml_power(y, 2))), '@(x,y,z)x.*y+y.^2'))
    lapF = ml.ml_dispatch('laplacian', F)
    lapF1 = ml.ml_add(ml.ml_add(ml.diff(ml.ml_get(F, 1), 2, 1), ml.diff(ml.ml_get(F, 1), 2, 2)), ml.diff(ml.ml_get(F, 1), 2, 3))
    lapF2 = ml.ml_add(ml.ml_add(ml.diff(ml.ml_get(F, 2), 2, 1), ml.diff(ml.ml_get(F, 2), 2, 2)), ml.diff(ml.ml_get(F, 2), 2, 3))
    lapF3 = ml.ml_add(ml.ml_add(ml.diff(ml.ml_get(F, 3), 2, 1), ml.diff(ml.ml_get(F, 3), 2, 2)), ml.diff(ml.ml_get(F, 3), 2, 3))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(lapF1, ml.ml_get(lapF, 1))), tol), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(lapF2, ml.ml_get(lapF, 2))), tol), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(lapF3, ml.ml_get(lapF, 3))), tol), 6)
    return pass_
