"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/deltafun/test_isequal.m via matlab-backends (NumPy)."""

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

def test_isequal(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    d1 = ml.ml_empty()
    d2 = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    d1 = deltafun()
    d2 = deltafun()
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isequal(d1, ml.ml_empty())) and ml.ml_bool(ml.isequal(ml.ml_empty(), d1)))) and ml.ml_bool(ml.isequal(d1, d2))), 1)
    f = fun.constructor((lambda x: ml.exp(x)))
    mag = ml.rand(5, 5)
    loc = ml.rand(1, 5)
    d1 = deltafun(f, ml.struct('deltaMag', mag, 'deltaLoc', loc))
    d2 = deltafun(f, ml.struct('deltaMag', mag, 'deltaLoc', loc))
    pass_ = ml.ml_set(pass_, ml.isequal(d1, d2), 2)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(d1, ml.ml_mtimes(0.992312341234, d2))), 3)
    d2 = ml.ml_setfield(d2, 'deltaMag', ml.ml_get(ml.ml_getfield(d2, 'deltaMag', False), ml.ml_colon(1, ml.ml_sub(ml.ml_end(ml.ml_getfield(d2, 'deltaMag', False), 0, 2), 1)), ml.ML_COLON))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(d1, d2)), 4)
    d1 = ml.ml_setfield(d1, 'deltaMag', ml.ml_get(ml.ml_getfield(d1, 'deltaMag', False), ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(ml.ml_end(ml.ml_getfield(d1, 'deltaMag', False), 1, 2), 1))))
    d1 = ml.ml_setfield(d1, 'deltaLoc', ml.ml_get(ml.ml_getfield(d1, 'deltaLoc', False), ml.ml_colon(1, ml.ml_sub(ml.ml_end(ml.ml_getfield(d1, 'deltaLoc', False), 0, 1), 1))))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(d1, d2)), 5)
    f = bndfun(ml.sin)
    d1 = deltafun(f, ml.struct('deltaMag', 1, 'deltaLoc', 0))
    d2 = deltafun(f, ml.struct('deltaMag', ml.ml_vertcat(1, 0), 'deltaLoc', 0))
    pass_ = ml.ml_set(pass_, ml.isequal(d1, d2), 6)
    d1 = deltafun(f, ml.ml_empty())
    d2 = deltafun(bndfun(ml.ml_empty()), ml.ml_empty())
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(d1, d2)), 7)
    return pass_
