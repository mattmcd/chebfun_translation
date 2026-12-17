"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/deltafun/test_diff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_diff(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    mag = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'deltaTol')
    a = ml.ml_neg(4)
    b = 4
    d = deltafun()
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isempty(ml.diff(d))) and ml.ml_bool(ml.isempty(ml.diff(d, 4)))), 1)
    f = bndfun(ml.sin, ml.struct('domain', ml.ml_horzcat(a, b)))
    d = deltafun(f, ml.struct('deltaMag', 1, 'deltaLoc', 0))
    pass_ = ml.ml_set(pass_, ml.isequal(d, ml.diff(d, 0)), 2)
    f = fun.constructor((lambda x: ml.exp(x)), ml.struct('domain', ml.ml_horzcat(a, b)))
    mag = ml.rand(4, 4)
    mag = ml.ml_set(mag, 1, 4, 4)
    loc = ml.sort(ml.rand(1, 4))
    d = deltafun(f, ml.struct('deltaMag', mag, 'deltaLoc', loc))
    dp4 = ml.diff(d, 4)
    pass_ = ml.ml_set(pass_, ml.ml_dispatch('iszero', ml.ml_sub(ml.diff(f, 4), ml.ml_getfield(dp4, 'funPart'))), 3)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_getfield(dp4, 'deltaLoc'), loc), ml.inf), 0), 4)
    A = ml.ml_sub(ml.ml_vertcat(ml.zeros(4, 4), mag), ml.ml_getfield(dp4, 'deltaMag'))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.ml_get(A, ml.ML_COLON))), 5)
    return pass_
