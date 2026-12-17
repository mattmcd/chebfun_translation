"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/deltafun/test_isempty.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isempty(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    d = deltafun()
    pass_ = ml.ml_set(pass_, ml.isempty(d), 1)
    f = bndfun(ml.ml_empty())
    d = deltafun(f)
    pass_ = ml.ml_set(pass_, ml.isempty(d), 2)
    d = deltafun(f, ml.ml_empty())
    pass_ = ml.ml_set(pass_, ml.isempty(d), 3)
    d = deltafun(f, ml.struct('deltaMag', ml.ml_empty(), 'deltaLoc', ml.ml_empty()))
    pass_ = ml.ml_set(pass_, ml.isempty(d), 4)
    return pass_
