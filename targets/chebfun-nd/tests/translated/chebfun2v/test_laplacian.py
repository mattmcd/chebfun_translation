"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_laplacian.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_laplacian(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(50, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    F = chebfun2v(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'), ml.ml_anon((lambda x, y: ml.sin(y)), '@(x,y)sin(y)'))
    lapF1 = ml.ml_add(ml.diff(ml.ml_get(F, 1), 2, 1), ml.diff(ml.ml_get(F, 1), 2, 2))
    lapF2 = ml.ml_add(ml.diff(ml.ml_get(F, 2), 2, 1), ml.diff(ml.ml_get(F, 2), 2, 2))
    lapF = ml.ml_dispatch('laplacian', F)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(lapF1, ml.ml_get(lapF, 1))), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(lapF2, ml.ml_get(lapF, 2))), tol), 2)
    F = chebfun2v(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'), ml.ml_anon((lambda x, y: ml.sin(y)), '@(x,y)sin(y)'), ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_times(x, y), ml.ml_power(y, 2))), '@(x,y)x.*y+y.^2'))
    lapF1 = ml.ml_add(ml.diff(ml.ml_get(F, 1), 2, 1), ml.diff(ml.ml_get(F, 1), 2, 2))
    lapF2 = ml.ml_add(ml.diff(ml.ml_get(F, 2), 2, 1), ml.diff(ml.ml_get(F, 2), 2, 2))
    lapF3 = ml.ml_add(ml.diff(ml.ml_get(F, 3), 2, 1), ml.diff(ml.ml_get(F, 3), 2, 2))
    lapF = ml.ml_dispatch('laplacian', F)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(lapF1, ml.ml_get(lapF, 1))), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(lapF2, ml.ml_get(lapF, 2))), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(lapF3, ml.ml_get(lapF, 3))), tol), 3)
    return pass_
