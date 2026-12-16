"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_tan.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_tan(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    f = chebfun('tan(x)', ml.ml_mtimes(ml.pi, ml.ml_colon(ml.ml_mrdivide(ml.ml_neg(5), 2), ml.ml_mrdivide(5, 2))), pref, 'exps', ml.ml_neg(ml.ones(1, 6)))
    pass_ = ml.ml_lt(ml.length(f), ml.ml_mpower(2, 16))
    return pass_
