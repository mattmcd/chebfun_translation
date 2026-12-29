"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/mergeColumns.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mergeColumns(A: Any = _UNSET, v: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (A, v, pref) if _a is not _UNSET])
        if A is not _UNSET:
            A = ml.ml_copy(A)
        if v is not _UNSET:
            v = ml.ml_copy(v)
        I = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(pref)))):
            pref = chebfunpref()
        tol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'proximityTol')
        m = ml.size(A, 2)
        if ml.ml_bool((ml.ml_bool(ml.ml_ne(ml.length(v), m)) or ml.ml_bool(ml.ml_gt(ml.size(v, 1), 1)))):
            ml.error('CHEBFUN:DELTAFUN:mergeColumns:mergeColumns', 'Number of columns of A should be equal to the length of the vector v.')
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, v)
        v = _out_0
        idx = _out_1
        A = ml.ml_get(A, ml.ML_COLON, idx)
        I = ml.ml_empty()
        j = 2
        for k in ml.ml_iter(ml.ml_colon(2, m)):
            p = (ml.ml_bool(ml.ml_eq(ml.ml_get(v, j), 0)) and ml.ml_bool(ml.ml_eq(ml.ml_get(v, ml.ml_sub(j, 1)), 0)))
            if ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_get(v, ml.ml_colon(ml.ml_sub(j, 1), j))), ml.ml_mtimes(10, ml.eps)))):
                p = ml.ml_or(p, ml.true)
            vcMax = ml.max(ml.abs(ml.ml_horzcat(ml.ml_get(v, j), ml.ml_get(v, ml.ml_sub(j, 1)))))
            p = ml.ml_or(p, ml.ml_lt(ml.ml_mrdivide(ml.abs(ml.ml_sub(ml.ml_get(v, j), ml.ml_get(v, ml.ml_sub(j, 1)))), vcMax), tol))
            if ml.ml_bool(p):
                A = ml.ml_set_cow(A, ml.ml_add(ml.ml_get(A, ml.ML_COLON, ml.ml_sub(j, 1)), ml.ml_get(A, ml.ML_COLON, j)), ml.ML_COLON, ml.ml_sub(j, 1))
                A = ml.ml_set_cow(A, ml.ml_empty(), ml.ML_COLON, j)
                v = ml.ml_set_cow(v, ml.ml_empty(), j)
                I = ml.ml_horzcat(I, k)
            else:
                j = ml.ml_add(j, 1)
        return ml.ml_return_n(_nargout, A, v, I)
