"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/cleanColumns.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cleanColumns(A: Any = _UNSET, v: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (A, v, pref) if _a is not _UNSET])
        if A is not _UNSET:
            A = ml.ml_copy(A)
        if v is not _UNSET:
            v = ml.ml_copy(v)
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(pref)))):
            pref = chebfunpref()
        deltaTol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'deltaTol')
        m = ml.size(A, 2)
        if ml.ml_bool((ml.ml_bool(ml.ml_ne(ml.length(v), m)) or ml.ml_bool(ml.ml_gt(ml.size(v, 1), 1)))):
            ml.error('CHEBFUN:DELTAFUN:cleanColumns:cleanColumns', 'Number of columns of A should equal the length of the vector v.')
        j = 1
        for k in ml.ml_iter(ml.ml_colon(1, m)):
            if ml.ml_bool(ml.ml_lt(ml.max(ml.abs(ml.ml_get(A, ml.ML_COLON, j))), deltaTol)):
                v = ml.ml_set_cow(v, ml.ml_empty(), j)
                A = ml.ml_set_cow(A, ml.ml_empty(), ml.ML_COLON, j)
            else:
                j = ml.ml_add(j, 1)
        return ml.ml_return_n(_nargout, A, v)
