"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3v/test_divergence.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_divergence(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    F = chebfun3v(ml.ml_anon((lambda x, y, z: ml.cos(x)), '@(x,y,z)cos(x)'), ml.ml_anon((lambda x, y, z: ml.sin(y)), '@(x,y,z)sin(y)'), ml.ml_anon((lambda x, y, z: ml.exp(z)), '@(x,y,z)exp(z)'))
    divF = ml.ml_add(ml.ml_add(ml.diff(ml.ml_get(F, 1), 1, 1), ml.diff(ml.ml_get(F, 2), 1, 2)), ml.diff(ml.ml_get(F, 3), 1, 3))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(divF, ml.ml_dispatch('divergence', F))), tol), 1)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('laplacian', f), ml.ml_dispatch('divergence', ml.ml_dispatch('gradient', f)))), tol), 2)
    F = chebfun3v(ml.ml_anon((lambda x, y, z: ml.cos(x)), '@(x,y,z)cos(x)'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.sin(y), ml.exp(z))), '@(x,y,z)sin(y).*exp(z)'))
    divF = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_neg(ml.sin(x)), ml.ml_times(ml.cos(y), ml.exp(z)))), '@(x,y,z)-sin(x)+cos(y).*exp(z)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(divF, ml.ml_dispatch('divergence', F)), ml.inf), tol), 3)
    return pass_
