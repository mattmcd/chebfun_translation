"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_permute.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_permute(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    f = chebfun(ml.sin, pref)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(f, ml.permute(f, ml.ml_horzcat(1, 2)))), 0), 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_transpose(f), ml.permute(f, ml.ml_horzcat(2, 1)))), 0), 2)
    try:
        ml.permute(f, ml.ml_horzcat(1, 1))
        pass_ = ml.ml_set(pass_, ml.false, 3)
    except Exception:
        pass_ = ml.ml_set(pass_, ml.true, 3)
    try:
        ml.permute(f, ml.ml_horzcat(1, 3))
        pass_ = ml.ml_set(pass_, ml.false, 4)
    except Exception:
        pass_ = ml.ml_set(pass_, ml.true, 4)
    return pass_
