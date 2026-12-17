"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/deltafun/test_zeroDeltaFun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_zeroDeltaFun(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    dTol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'deltaTol')
    d = deltafun.zeroDeltaFun()
    pass_ = ml.ml_set(pass_, ml.ml_dispatch('iszero', ml.ml_getfield(d, 'funPart')), 1)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(ml.ml_getfield(d, 'funPart'), 'domain'), ml.ml_horzcat(ml.ml_neg(1), 1))), 2)
    pass_ = ml.ml_set(pass_, ml.isempty(ml.ml_getfield(d, 'deltaMag')), 3)
    pass_ = ml.ml_set(pass_, ml.isempty(ml.ml_getfield(d, 'deltaLoc')), 4)
    d = deltafun.zeroDeltaFun(ml.ml_horzcat(4, 5))
    pass_ = ml.ml_set(pass_, ml.ml_dispatch('iszero', ml.ml_getfield(d, 'funPart')), 5)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(ml.ml_getfield(d, 'funPart'), 'domain'), ml.ml_horzcat(4, 5))), 6)
    pass_ = ml.ml_set(pass_, ml.isempty(ml.ml_getfield(d, 'deltaMag')), 7)
    pass_ = ml.ml_set(pass_, ml.isempty(ml.ml_getfield(d, 'deltaLoc')), 8)
    return pass_
