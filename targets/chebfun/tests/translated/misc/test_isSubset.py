"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_isSubset.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
isSubset = LazySymbol('chebfun_target.translated.isSubset', 'isSubset')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isSubset(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
    A = ml.ml_horzcat(0, 2)
    B = ml.ml_horzcat(0, 2)
    pass_ = ml.ml_set(pass_, isSubset(A, B, tol), 1)
    B = ml.ml_horzcat(0, 1)
    pass_ = ml.ml_set(pass_, ml.ml_not(isSubset(A, B, tol)), 2)
    A = ml.ml_horzcat(ml.ml_neg(0.7), ml.ml_neg(0.5))
    B = ml.ml_horzcat(ml.ml_neg(1), 1)
    pass_ = ml.ml_set(pass_, isSubset(A, B, tol), 3)
    A = ml.ml_horzcat(ml.ml_neg(ml.eps), 1)
    B = ml.ml_horzcat(0, 1)
    pass_ = ml.ml_set(pass_, isSubset(A, B, tol), 4)
    A = ml.ml_horzcat(ml.ml_neg(0.7), ml.ml_neg(0.5), 1, 2)
    B = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 3)
    pass_ = ml.ml_set(pass_, isSubset(A, B, tol), 5)
    B = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1)
    pass_ = ml.ml_set(pass_, ml.ml_not(isSubset(A, B, tol)), 6)
    A = ml.ml_horzcat(ml.ml_neg(1), 1, 0, 1, ml.ml_neg(1), 1)
    B = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1)
    pass_ = ml.ml_set(pass_, isSubset(A, B, tol), 7)
    A = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(2), 1, ml.ml_neg(1), 1)
    pass_ = ml.ml_set(pass_, ml.ml_not(isSubset(A, B, tol)), 8)
    return pass_
