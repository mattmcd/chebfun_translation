"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfunv/test_subsref.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_subsref(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = diskfun(ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(ml.ml_mtimes(10, x), y))), '@(x,y)sin(10*x.*y)'))
    F = ml.ml_vertcat(f, f)
    G = ml.ml_get(F, 1)
    exact = ml.ml_getfield(G, 'pivotValues')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(exact, ml.ml_getfield(ml.ml_get(F, 1), 'pivotValues'))), tol), 1)
    return pass_
