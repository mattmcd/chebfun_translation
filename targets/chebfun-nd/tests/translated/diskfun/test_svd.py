"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_svd.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_svd() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = diskfun(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, ml.ml_power(y, 2)))), '@(x,y)cos(x.*y.^2)'))
    s = ml.svd(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_power(ml.norm(f), 2), ml.sum(ml.ml_power(s, 2)))), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_get(s, ml.ml_end(s, 0, 1)), ml.ml_mtimes(1e1, tol)), 2)
    g = ml.ml_mtimes(100, f)
    t = ml.svd(g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(s, ml.ml_mrdivide(t, 100))), tol), 3)
    return pass_
