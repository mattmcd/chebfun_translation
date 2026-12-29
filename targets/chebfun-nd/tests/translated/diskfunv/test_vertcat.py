"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfunv/test_vertcat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_vertcat(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = diskfun(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x), y))), '@(x,y)cos(2*pi*x.*y)'))
    g = diskfun(ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x), y))), '@(x,y)sin(2*pi*x.*y)'))
    F = ml.ml_vertcat(f, g)
    Gc = ml.ml_getfield(F, 'components')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_cell_get(Gc, 1), f)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_cell_get(Gc, 2), g)), tol), j)
    j = ml.ml_add(j, 1)
    G = diskfunv(f, g)
    Gc = ml.ml_getfield(G, 'components')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_cell_get(Gc, 1), f)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_cell_get(Gc, 2), g)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(G, F)), tol), j)
    return pass_
