"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_changeTech.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_changeTech(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = 1e-14
    f = chebfun((lambda x: ml.cos(x)), ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi)))
    g = ml.ml_dispatch('changeTech', f, trigtech)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), 1), 'tech'), trigtech), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g), ml.inf), tol), 2)
    f = chebfun((lambda x: ml.cos(x)), ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi)), 'trig')
    tech = ml.ml_getfield(pref, 'tech')
    g = ml.ml_dispatch('changeTech', f, tech)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), 1), 'tech'), tech), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g), ml.inf), tol), 4)
    return pass_
