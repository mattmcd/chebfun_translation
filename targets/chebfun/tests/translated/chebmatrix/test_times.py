"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebmatrix/test_times.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_times(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    x = chebfun((lambda x: x), pref)
    xMat = ml.ml_vertcat(ml.ml_horzcat(x, ml.ml_mtimes(2, x)), ml.ml_horzcat(ml.ml_mtimes(3, x), ml.ml_mtimes(4, x)))
    A = ml.ml_mtimes(ml.ml_vertcat(ml.ml_horzcat(1, 2), ml.ml_horzcat(3, 4)), xMat)
    B = ml.ml_vertcat(ml.ml_horzcat(ml.ml_mtimes(7, x), ml.ml_mtimes(10, x)), ml.ml_horzcat(ml.ml_mtimes(15, x), ml.ml_mtimes(22, x)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(A, B)), 1e-10), 1)
    f = chebmatrix(ml.ml_horzcat(ml.sin(x), ml.cos(x)))
    g = ml.ml_times(ml.ml_horzcat(2, 3), f)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_dispatch('numColumns', ml.ml_cell_get(g, 1)), 1), 2)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_add(ml.norm(ml.ml_sub(ml.ml_cell_get(g, 1), ml.ml_mtimes(2, ml.sin(x)))), ml.norm(ml.ml_sub(ml.ml_cell_get(g, 2), ml.ml_mtimes(3, ml.cos(x))))), 0), 3)
    h = ml.ml_add(f, g)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_add(ml.norm(ml.ml_sub(ml.ml_cell_get(h, 1), ml.ml_mtimes(3, ml.sin(x)))), ml.norm(ml.ml_sub(ml.ml_cell_get(h, 2), ml.ml_mtimes(4, ml.cos(x))))), 0), 4)
    return pass_
