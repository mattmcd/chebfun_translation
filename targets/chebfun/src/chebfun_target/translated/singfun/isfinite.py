"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/isfinite.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isfinite(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    tol = ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'blowupPrefs'), 'exponentTol')
    out = (ml.ml_bool(ml.all(ml.ml_gt(ml.ml_getfield(f, 'exponents'), ml.ml_neg(tol)))) and ml.ml_bool(ml.isfinite(ml.ml_getfield(f, 'smoothPart'))))
    return out
