"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/sinc.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sinc(F: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (F, pref) if _a is not _UNSET])
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        pref = chebfunpref()
    F = ml.compose(F, mysinc, pref)
    return F

def mysinc(x: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = ml.ml_rdivide(ml.sin(x), x)
    out = ml.ml_set_cow(out, 1, ml.ml_eq(x, 0))
    return out
