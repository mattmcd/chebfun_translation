"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_basic_arithmetic.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_basic_arithmetic(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    dom = ml.ml_horzcat(0, 3)
    u = chebfun(ml.sin, dom)
    A = chebop((lambda u: u), dom)
    B = chebop((lambda u: u), dom)
    C = ml.ml_add(A, B)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_add(ml.ml_get(A, u), ml.ml_get(B, u)), ml.ml_get(C, u))), 0), 1)
    C = ml.ml_sub(A, B)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_get(C, u)), 0), 2)
    C = ml.ml_neg(B)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_add(ml.ml_get(B, u), ml.ml_get(C, u))), 0), 3)
    C = ml.ml_mtimes(2, A)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_mtimes(2, ml.ml_get(A, u)), ml.ml_get(C, u))), 0), 4)
    C = ml.ml_times(2, A)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_mtimes(2, ml.ml_get(A, u)), ml.ml_get(C, u))), 0), 5)
    C = ml.ml_mrdivide(A, 2)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_mrdivide(ml.ml_get(A, u), 2), ml.ml_get(C, u))), 0), 6)
    C = ml.ml_rdivide(A, 2)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_mrdivide(ml.ml_get(A, u), 2), ml.ml_get(C, u))), 0), 7)
    I = ml.eye(A)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(u, ml.ml_get(I, u))), 0), 8)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_sub(A, I), u), ml.ml_sub(ml.ml_get(A, u), u))), 0), 9)
    return pass_
