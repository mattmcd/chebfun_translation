"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/cleanRows.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cleanRows(A: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (A, pref) if _a is not _UNSET])
    if A is not _UNSET:
        A = ml.ml_copy(A)
    if ml.ml_bool(ml.isempty(A)):
        return A
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(pref)))):
        pref = chebfunpref()
    deltaTol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'deltaTol')
    while ml.ml_bool(ml.ml_lt(ml.max(ml.abs(ml.ml_get(A, ml.ml_end(A, 0, 2), ml.ML_COLON))), deltaTol)):
        A = ml.ml_set_cow(A, ml.ml_empty(), ml.ml_end(A, 0, 2), ml.ML_COLON)
    return A
