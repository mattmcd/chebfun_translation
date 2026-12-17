"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/deltafun/test_anyDelta.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_anyDelta(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    d = deltafun()
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.ml_dispatch('anyDelta', d)), 1)
    f = fun.constructor((lambda x: ml.exp(x)))
    mag = ml.rand(5, 5)
    loc = ml.rand(1, 5)
    d = deltafun(f, ml.struct('deltaMag', mag, 'deltaLoc', loc))
    pass_ = ml.ml_set(pass_, ml.ml_dispatch('anyDelta', d), 2)
    d = deltafun(f, ml.struct('deltaMag', 1, 'deltaLoc', 0))
    pass_ = ml.ml_set(pass_, ml.ml_dispatch('anyDelta', d), 3)
    deltaTol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'deltaTol')
    d = deltafun(f, ml.struct('deltaMag', ml.ml_mrdivide(deltaTol, 2), 'deltaLoc', 0))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.ml_dispatch('anyDelta', d)), 4)
    d = deltafun(f, ml.struct('deltaMag', ml.ml_empty(), 'deltaLoc', ml.ml_empty()))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.ml_dispatch('anyDelta', d)), 5)
    return pass_
