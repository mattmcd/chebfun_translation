"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_roots10.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_roots10(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_sub(x, 1), ml.ml_add(ml.cos(ml.ml_times(x, ml.ml_power(y, 2))), 2))), '@(x,y)(x-1).*(cos(x.*y.^2)+2)'))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.sin(ml.ml_mtimes(ml.ml_mtimes(8, ml.pi), y)), ml.ml_add(ml.cos(ml.ml_times(x, y)), 2))), '@(x,y)sin(8*pi*y).*(cos(x.*y)+2)'))
    r2 = ml.roots(ml.ml_vertcat(f, g), 'resultant')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(ml.ml_get(r2, ml.ML_COLON, 1)), 1)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(ml.ml_get(r2, ml.ML_COLON, 2)), ml.ml_transpose(ml.linspace(ml.ml_neg(1), 1, 17)))), tol), j)
    j = ml.ml_add(j, 1)
    return pass_
