"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/deltafun/test_innerProduct.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_innerProduct(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'deltaTol')
    d = deltafun()
    f = deltafun(fun.constructor((lambda x: ml.exp(x))), ml.ml_empty())
    zf = fun.constructor((lambda x: ml.ml_times(0, x)))
    mag = ml.rand(1, 5)
    loc = ml.rand(1, 5)
    g = deltafun(ml.ml_getfield(f, 'funPart'), ml.struct('deltaMag', mag, 'deltaLoc', loc))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isempty(ml.ml_dispatch('innerProduct', d, d))) and ml.ml_bool(ml.isempty(ml.ml_dispatch('innerProduct', d, g))))) and ml.ml_bool(ml.isempty(ml.ml_dispatch('innerProduct', g, d)))), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('innerProduct', g, f), ml.ml_add(ml.sum(ml.ml_times(mag, ml.feval(f, loc))), ml.sum(ml.ml_times(f, f))))), tol), 2)
    d = deltafun(zf, ml.struct('deltaMag', ml.ml_vertcat(0, 1), 'deltaLoc', 0))
    g = deltafun(f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.ml_dispatch('innerProduct', d, g), ml.feval(ml.diff(g), 0))), tol), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('innerProduct', ml.diff(d), g), ml.feval(ml.diff(ml.diff(g)), 0))), tol), 4)
    loc = ml.ml_horzcat(ml.ml_neg(0.5), 0, 0.5)
    mag = ml.ml_vertcat(ml.ml_horzcat(1, 2, 3), ml.ml_horzcat(ml.ml_neg(1), 0, 1), ml.ml_horzcat(0, 0, 1))
    d = deltafun(zf, ml.struct('deltaMag', mag, 'deltaLoc', loc))
    ip = ml.ml_add(ml.ml_sub(ml.sum(ml.ml_times(ml.ml_get(mag, 1, ml.ML_COLON), ml.feval(f, loc))), ml.sum(ml.ml_times(ml.ml_get(mag, 2, ml.ML_COLON), ml.feval(ml.diff(f), loc)))), ml.sum(ml.ml_times(ml.ml_get(mag, 3, ml.ML_COLON), ml.feval(ml.diff(f, 2), loc))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('innerProduct', g, d), ip)), tol), 5)
    d = deltafun(zf, ml.struct('deltaMag', 1, 'deltaLoc', 0))
    ip = ml.ml_dispatch('innerProduct', d, d)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isinf(ip)) and ml.ml_bool(ml.ml_gt(ip, 0))), 6)
    ip = ml.ml_dispatch('innerProduct', d, ml.ml_neg(d))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isinf(ip)) and ml.ml_bool(ml.ml_lt(ip, 0))), 7)
    return pass_
