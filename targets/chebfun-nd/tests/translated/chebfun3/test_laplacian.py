"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_laplacian.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_laplacian(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(50, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    F = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(ml.ml_times(x, z)), ml.sin(ml.ml_times(y, z)))), '@(x,y,z)cos(x.*z)+sin(y.*z)'))
    lapF = ml.ml_dispatch('laplacian', F)
    lapF1 = ml.ml_add(ml.ml_add(ml.diff(F, 2, 1), ml.diff(F, 2, 2)), ml.diff(F, 2, 3))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(lapF1, lapF)), tol), 1)
    F = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(ml.cos(x), ml.ml_times(y, z)), ml.ml_power(z, 2))), '@(x,y,z)cos(x)+y.*z+z.^2'))
    lapF = ml.ml_dispatch('laplacian', F)
    lapF1 = ml.ml_add(ml.ml_add(ml.diff(F, 2, 1), ml.diff(F, 2, 2)), ml.diff(F, 2, 3))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(lapF1, lapF)), tol), 2)
    return pass_
