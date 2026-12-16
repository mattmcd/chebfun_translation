"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_polyval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_polyval(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(666)
    c = ml.rand(3, 1)
    x = chebfun('x', ml.ml_horzcat(0, ml.pi), pref)
    f = ml.polyval(c, x)
    err = ml.norm(ml.ml_sub(ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_get(c, 1), ml.ml_power(x, 2)), ml.ml_mtimes(ml.ml_get(c, 2), x)), ml.ml_get(c, 3)), f), ml.inf)
    tol = ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(10, tol)), 1)
    x1 = x
    x2 = ml.ml_power(x, 2)
    xx = ml.ml_horzcat(x1, x2)
    f2 = ml.polyval(c, xx)
    g1 = ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_get(c, 1), ml.ml_power(x1, 2)), ml.ml_mtimes(ml.ml_get(c, 2), x1)), ml.ml_get(c, 3))
    g2 = ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_get(c, 1), ml.ml_power(x2, 2)), ml.ml_mtimes(ml.ml_get(c, 2), x2)), ml.ml_get(c, 3))
    err1 = ml.norm(ml.ml_sub(g1, ml.ml_get(f2, ml.ML_COLON, 1)), ml.inf)
    err2 = ml.norm(ml.ml_sub(g2, ml.ml_get(f2, ml.ML_COLON, 2)), ml.inf)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(ml.ml_horzcat(err1, err2), ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', f2)))), 2)
    seedRNG(667)
    c2 = ml.rand(3, 1)
    cc = ml.ml_horzcat(c, c2)
    f3 = ml.polyval(cc, x)
    g4 = ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_get(c2, 1), ml.ml_power(x, 2)), ml.ml_mtimes(ml.ml_get(c2, 2), x)), ml.ml_get(c2, 3))
    err3 = ml.norm(ml.ml_sub(g1, ml.ml_get(f3, ml.ML_COLON, 1)), ml.inf)
    err4 = ml.norm(ml.ml_sub(g4, ml.ml_get(f3, ml.ML_COLON, 2)), ml.inf)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(ml.ml_horzcat(err3, err4), ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', f3)))), 3)
    try:
        ml.polyval(cc, xx)
        pass_ = ml.ml_set(pass_, 0, 4)
    except Exception:
        pass_ = ml.ml_set(pass_, ml.true, 4)
    return pass_
