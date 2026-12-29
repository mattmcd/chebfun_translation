"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_roots03.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_roots03(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_sub(ml.ml_add(ml.ml_power(ml.ml_sub(x, 0.3), 2), ml.ml_mtimes(2, ml.ml_power(ml.ml_add(y, 0.3), 2))), 1)), '@(x,y)((x-.3).^2+2*(y+0.3).^2-1)'))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_times(ml.ml_sub(ml.ml_add(ml.ml_power(ml.ml_sub(x, 0.49), 2), ml.ml_power(ml.ml_add(y, 0.5), 2)), 1), ml.ml_sub(ml.ml_add(ml.ml_power(ml.ml_add(x, 0.5), 2), ml.ml_power(ml.ml_add(y, 0.5), 2)), 1)), ml.ml_sub(ml.ml_add(ml.ml_power(ml.ml_sub(x, 1), 2), ml.ml_power(ml.ml_sub(y, 0.5), 2)), 1))), '@(x,y)((x-.49).^2+(y+.5).^2-1).*((x+0.5).^2+(y+0.5).^2-1).*((x-1).^2+(y-0.5).^2-1)'))
    r2 = ml.roots(ml.ml_vertcat(f, g), 'resultant')
    pass_ = ml.ml_set_cow(pass_, ml.ml_not(ml.ml_sub(ml.length(r2), 4)), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_get(f, ml.ml_get(r2, ml.ML_COLON, 1), ml.ml_get(r2, ml.ML_COLON, 2))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_get(g, ml.ml_get(r2, ml.ML_COLON, 1), ml.ml_get(r2, ml.ML_COLON, 2))), ml.ml_mtimes(1e2, tol)), j)
    j = ml.ml_add(j, 1)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_sub(ml.ml_add(ml.ml_power(ml.ml_sub(x, 0.1), 2), ml.ml_mtimes(2, ml.ml_power(ml.ml_sub(y, 0.1), 2))), 1), ml.ml_sub(ml.ml_add(ml.ml_power(ml.ml_add(x, 0.3), 2), ml.ml_mtimes(2, ml.ml_power(ml.ml_sub(y, 0.2), 2))), 1)), ml.ml_sub(ml.ml_add(ml.ml_power(ml.ml_sub(x, 0.3), 2), ml.ml_mtimes(2, ml.ml_power(ml.ml_add(y, 0.15), 2))), 1)), ml.ml_sub(ml.ml_add(ml.ml_power(ml.ml_sub(x, 0.13), 2), ml.ml_mtimes(2, ml.ml_power(ml.ml_add(y, 0.15), 2))), 1))), '@(x,y)((x-0.1).^2+2*(y-0.1).^2-1).*((x+0.3).^2+2*(y-0.2).^2-1).*((x-0.3).^2+2*(y+0.15).^2-1).*((x-0.13).^2+2*(y+0.15).^2-1)'))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_sub(ml.ml_add(ml.ml_mtimes(2, ml.ml_power(ml.ml_add(x, 0.1), 2)), ml.ml_power(ml.ml_add(y, 0.1), 2)), 1), ml.ml_sub(ml.ml_add(ml.ml_mtimes(2, ml.ml_power(ml.ml_add(x, 0.1), 2)), ml.ml_power(ml.ml_sub(y, 0.1), 2)), 1)), ml.ml_sub(ml.ml_add(ml.ml_mtimes(2, ml.ml_power(ml.ml_sub(x, 0.3), 2)), ml.ml_power(ml.ml_sub(y, 0.15), 2)), 1)), ml.ml_sub(ml.ml_add(ml.ml_power(ml.ml_sub(x, 0.21), 2), ml.ml_mtimes(2, ml.ml_power(ml.ml_sub(y, 0.15), 2))), 1))), '@(x,y)(2*(x+0.1).^2+(y+0.1).^2-1).*(2*(x+0.1).^2+(y-0.1).^2-1).*(2*(x-0.3).^2+(y-0.15).^2-1).*((x-0.21).^2+2*(y-0.15).^2-1)'))
    r2 = ml.roots(ml.ml_vertcat(f, g), 'resultant')
    pass_ = ml.ml_set_cow(pass_, ml.ml_not(ml.ml_sub(ml.length(r2), 45)), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_get(f, ml.ml_get(r2, ml.ML_COLON, 1), ml.ml_get(r2, ml.ML_COLON, 2))), ml.ml_mtimes(10, tol)), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_get(g, ml.ml_get(r2, ml.ML_COLON, 1), ml.ml_get(r2, ml.ML_COLON, 2))), ml.ml_mtimes(100, tol)), j)
    j = ml.ml_add(j, 1)
    return pass_
