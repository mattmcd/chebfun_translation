"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_shortPulses.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_shortPulses(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    pref = ml.ml_empty()
    t = chebfun('t', ml.ml_horzcat(0, 2))
    L = chebop((lambda t: ml.ml_add(ml.diff(t), t)), ml.ml_horzcat(0, 2), 1, ml.ml_empty())
    uNoPulse = ml.ml_mldivide(L, 0)
    longPulse = ml.ml_times(ml.ml_mtimes(20, ml.ml_gt(t, 1)), ml.ml_lt(t, 1.2))
    uLongPulse = ml.ml_mldivide(L, longPulse)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(uLongPulse, 'domain'), ml.ml_horzcat(0, 1, 1.2, 2)))) and ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_sub(uNoPulse, uLongPulse)), 0.1))), 1)
    shortPulse = ml.ml_times(ml.ml_mtimes(20, ml.ml_gt(t, 1)), ml.ml_lt(t, 1.05))
    uShortPulse = ml.ml_mldivide(L, shortPulse)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(uShortPulse, 'domain'), ml.ml_horzcat(0, 1, 1.05, 2)))) and ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_sub(uNoPulse, uShortPulse)), 0.1))), 2)
    pref = cheboppref()
    pref = ml.ml_setfield(pref, 'ivpRestartSolver', ml.false)
    uNoRestart = ml.ml_dispatch('solveivp', L, shortPulse, pref)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(uShortPulse, 'domain'), ml.ml_horzcat(0, 1, 1.05, 2)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(uNoPulse, uNoRestart)), 1e-10))), 3)
    return pass_
