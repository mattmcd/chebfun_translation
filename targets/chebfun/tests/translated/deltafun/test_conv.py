"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/deltafun/test_conv.m via matlab-backends (NumPy)."""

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

def test_conv(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'deltaTol')
    d = deltafun()
    f = fun.constructor((lambda x: x))
    d1 = deltafun(f, ml.ml_empty())
    d2 = deltafun(bndfun(0), ml.struct('deltaMag', 1, 'deltaLoc', 0))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isempty(ml.conv(d, d))) and ml.ml_bool(ml.isempty(ml.conv(d, d1))))) and ml.ml_bool(ml.isempty(ml.conv(d1, d)))), 1)
    g = ml.conv(d1, d2)
    g = ml.ml_cell_get(g, 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.abs(ml.minandmax(ml.ml_sub(g, f)))), tol), 2)
    g = ml.conv(d1, ml.diff(d2))
    g = ml.ml_cell_get(g, 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.abs(ml.minandmax(ml.ml_sub(g, 1)))), tol), 3)
    return pass_
