"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_roots_slow.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_roots_slow(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.exp(ml.ml_sub(ml.ml_sub(x, ml.ml_mtimes(2, ml.ml_power(x, 2))), ml.ml_power(y, 2))), ml.sin(ml.ml_mtimes(10, ml.ml_add(ml.ml_add(x, y), ml.ml_times(x, ml.ml_power(y, 2))))))), '@(x,y)exp(x-2*x.^2-y.^2).*sin(10*(x+y+x.*y.^2))'))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.exp(ml.ml_add(ml.ml_add(ml.ml_neg(x), ml.ml_mtimes(2, ml.ml_power(y, 2))), ml.ml_times(x, ml.ml_power(y, 2)))), ml.sin(ml.ml_mtimes(10, ml.ml_sub(ml.ml_sub(x, y), ml.ml_times(ml.ml_mtimes(2, x), ml.ml_power(y, 2))))))), '@(x,y)exp(-x+2*y.^2+x.*y.^2).*sin(10*(x-y-2*x.*y.^2))'))
    r1 = ml.roots(ml.ml_vertcat(f, g), 'ms')
    r2 = ml.roots(ml.ml_vertcat(f, g), 'resultant')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(ml.ml_get(r1, ml.ML_COLON, 1)), ml.sort(ml.ml_get(r2, ml.ML_COLON, 1)))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(ml.ml_get(r1, ml.ML_COLON, 2)), ml.sort(ml.ml_get(r2, ml.ML_COLON, 2)))), tol), j)
    j = ml.ml_add(j, 1)
    return pass_
