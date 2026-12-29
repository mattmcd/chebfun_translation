"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_jacobian.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_jacobian(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    F = chebfun2v(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'), ml.ml_anon((lambda x, y: ml.sin(y)), '@(x,y)sin(y)'))
    Fx = ml.ml_dispatch('diffx', F)
    Fy = ml.ml_dispatch('diffy', F)
    jacF = ml.ml_sub(ml.ml_times(ml.ml_get(Fx, 1), ml.ml_get(Fy, 2)), ml.ml_times(ml.ml_get(Fx, 2), ml.ml_get(Fy, 1)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(jacF, ml.ml_dispatch('jacobian', F))), tol), 1)
    return pass_
