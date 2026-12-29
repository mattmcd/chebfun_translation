"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfunv/test_get.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_get(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_add(1, ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), ml.sin(ml.ml_mtimes(ml.pi, x)))), '@(x,y)1+sin(pi*x.*y)+sin(pi*x)'))
    g = diskfun(ml.ml_anon((lambda x, y: ml.cos(ml.ml_sub(1, ml.ml_times(x, y)))), '@(x,y)cos(1-x.*y)'))
    F = diskfunv(f, g)
    Fc = ml.ml_getfield(F, 'components')
    G = ml.ml_transpose(F)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_cell_get(Fc, 1), f)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_cell_get(Fc, 2), g)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(2, ml.ml_getfield(F, 'nComponents'))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_getfield(F, 'isTransposed'), 0), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_getfield(G, 'isTransposed'), 1), j)
    return pass_
