"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/deltafun/test_sum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_sum(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'deltaTol')
    d = deltafun()
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.sum(d), 0), 1)
    f = fun.constructor((lambda x: ml.exp(x)))
    mag = ml.rand(5, 5)
    loc = ml.rand(1, 5)
    d = deltafun(f, ml.struct('deltaMag', mag, 'deltaLoc', loc))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sum(d), ml.ml_add(ml.ml_sub(ml.exp(1), ml.exp(ml.ml_neg(1))), ml.sum(ml.ml_get(mag, 1, ml.ML_COLON)))), ml.inf), tol), 2)
    f = fun.constructor((lambda x: ml.sin(ml.ml_mtimes(ml.pi, x))))
    d = deltafun(f, ml.struct('deltaMag', ml.ml_horzcat(ml.ml_neg(1), 1), 'deltaLoc', ml.ml_horzcat(ml.ml_neg(1), 1)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sum(d), 0), ml.inf), tol), 3)
    return pass_
