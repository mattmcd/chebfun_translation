"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/deltafun/test_cumsum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_cumsum(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'deltaTol')
    d = deltafun()
    F = ml.cumsum(d)
    pass_ = ml.ml_set(pass_, ml.isempty(F), 1)
    f = fun.constructor((lambda x: ml.exp(x)))
    mag = ml.rand(5, 5)
    loc = ml.sort(ml.rand(1, 5))
    d = deltafun(f, ml.struct('deltaMag', mag, 'deltaLoc', loc))
    F = ml.cumsum(d)
    pass_ = ml.ml_set(pass_, ml.iscell(F), 2)
    f = fun.constructor((lambda x: ml.sin(ml.ml_mtimes(ml.pi, x))))
    d = deltafun(f, ml.struct('deltaMag', ml.ml_horzcat(ml.ml_neg(1), 1), 'deltaLoc', ml.ml_horzcat(ml.ml_neg(1), 1)))
    F = ml.cumsum(d)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(F, 'deltafun'))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(F, ml.ml_neg(1)), ml.ml_neg(1))), tol)))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(F, 1), ml.ml_neg(1))), tol))), 3)
    return pass_
