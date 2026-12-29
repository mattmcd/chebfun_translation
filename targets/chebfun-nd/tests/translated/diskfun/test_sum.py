"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_sum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_sum() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    g = diskfun()
    pass_ = ml.ml_set_cow(pass_, ml.isempty(ml.sum(g)), 1)
    pass_ = ml.ml_set_cow(pass_, ml.isempty(ml.sum(g, 2)), 2)
    g = diskfun(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_mtimes(0, x), 1)), '@(x,y)0*x+1'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sum(g), ml.ml_mrdivide(1, 2))), tol), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sum(g, 2), ml.ml_mtimes(2, ml.pi))), tol), 4)
    return pass_
