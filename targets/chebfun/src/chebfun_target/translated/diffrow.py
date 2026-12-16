"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/diffrow.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
diffmat = LazySymbol('chebfun_target.translated.diffmat', 'diffmat')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diffrow(n: Any = _UNSET, p: Any = _UNSET, x: Any = _UNSET, dom: Any = _UNSET, type: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (n, p, x, dom, type) if _a is not _UNSET])
    r = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 3)):
        dom = ml.ml_horzcat(ml.ml_neg(1), 1)
    if ml.ml_bool(ml.ml_le(_nargin, 4)):
        D = diffmat(ml.ml_horzcat(2, n), p, dom)
        if ml.ml_bool(ml.ml_eq(x, ml.ml_get(dom, 1))):
            r = ml.ml_get(D, 1, ml.ML_COLON)
        elif ml.ml_bool(ml.ml_eq(x, ml.ml_get(dom, 2))):
            r = ml.ml_get(D, ml.ml_end(D, 0, 2), ml.ML_COLON)
        else:
            ml.error('CHEBFUN:diffow', 'illegal value of x')
    if ml.ml_bool(ml.ml_eq(_nargin, 5)):
        D = diffmat(ml.ml_horzcat(n, n), p, dom, 'trig')
        if ml.ml_bool(ml.ml_eq(x, ml.ml_get(dom, 1))):
            r = ml.ml_get(D, 1, ml.ML_COLON)
        else:
            ml.error('CHEBFUN:diffow', 'illegal value of x')
    return r
