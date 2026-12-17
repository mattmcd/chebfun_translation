"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebmatrix/test_changeTech.m via matlab-backends (NumPy)."""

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
    f1 = chebfun((lambda x: ml.cos(x)), ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi)))
    f2 = chebfun((lambda x: ml.sin(x)), ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi)))
    F = ml.ml_vertcat(f1, f2)
    G = ml.ml_dispatch('changeTech', F, trigtech)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_cell_get(G, 1), 'funs', False), 1), 'tech'), trigtech), 1)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_cell_get(G, 2), 'funs', False), 1), 'tech'), trigtech), 2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_cell_get(F, 1), ml.ml_cell_get(G, 1)), ml.inf), tol), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_cell_get(F, 2), ml.ml_cell_get(G, 2)), ml.inf), tol), 4)
    f1 = chebfun((lambda x: ml.cos(x)), ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi)), 'trig')
    f2 = chebfun((lambda x: ml.sin(x)), ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi)), 'trig')
    F = ml.ml_vertcat(f1, f2)
    tech = ml.ml_getfield(pref, 'tech')
    G = ml.ml_dispatch('changeTech', F, tech)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_cell_get(G, 1), 'funs', False), 1), 'tech'), tech), 5)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_cell_get(G, 2), 'funs', False), 1), 'tech'), tech), 6)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_cell_get(F, 1), ml.ml_cell_get(G, 1)), ml.inf), tol), 7)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_cell_get(F, 2), ml.ml_cell_get(G, 2)), ml.inf), tol), 8)
    f1 = 1
    f2 = chebfun((lambda x: ml.cos(ml.ml_mtimes(10, x))), ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi)), 'trig')
    f3 = chebfun((lambda x: ml.sin(ml.ml_mtimes(10, x))), ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi)))
    F = ml.ml_vertcat(f1, f2, f3)
    G = ml.ml_dispatch('changeTech', F, trigtech)
    pass_ = ml.ml_set(pass_, ml.isnumeric(ml.ml_cell_get(G, 1)), 9)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.ml_cell_get(G, 1), 1), 10)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_cell_get(F, 2), ml.ml_cell_get(G, 2)), ml.inf), 0), 11)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_cell_get(G, 3), 'funs', False), 1), 'tech'), trigtech), 12)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_cell_get(F, 3), ml.ml_cell_get(G, 3)), ml.inf), tol), 13)
    return pass_
