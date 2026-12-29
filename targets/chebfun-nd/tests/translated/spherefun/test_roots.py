"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_roots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_roots(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e5, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = spherefun(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'))
    r = ml.roots(f)
    if ml.ml_bool(ml.ml_not(ml.isempty(r))):
        pass_ = ml.ml_set_cow(pass_, 1, 1)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, 1)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_add(2, z)), '@(x,y,z)2+z'))
    r = ml.roots(f)
    if ml.ml_bool(ml.isempty(r)):
        pass_ = ml.ml_set_cow(pass_, 1, 2)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, 2)
    f = spherefun(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'))
    r = ml.roots(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_get(ml.ml_cell_get(r, 1), ml.ML_COLON, 3)), tol), 3)
    f = spherefun(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
    r = ml.roots(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_get(ml.ml_cell_get(r, 1), ml.ML_COLON, 1)), tol), 4)
    f = spherefun(ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'))
    r = ml.roots(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_get(ml.ml_cell_get(r, 1), ml.ML_COLON, 2)), tol), 5)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(2, ml.sinh(ml.ml_times(ml.ml_times(ml.ml_mtimes(5, x), y), z)))), '@(x,y,z)2*sinh(5*x.*y.*z)'))
    r = ml.roots(f)
    for j in ml.ml_iter(ml.ml_colon(1, ml.length(r))):
        t = ml.ml_dispatch('sample', ml.ml_cell_get(r, j))
        fvals = ml.ml_get(f, ml.ml_get(t, ml.ML_COLON, 1), ml.ml_get(t, ml.ML_COLON, 2), ml.ml_get(t, ml.ML_COLON, 3))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(fvals, ml.inf), 1e-3), ml.ml_add(5, j))
    return pass_
