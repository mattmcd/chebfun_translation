"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/abs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2eps = LazySymbol('chebfun_nd.translated.chebfun2eps', 'chebfun2eps')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def abs(f: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.isempty(f)):
        return f
    if ml.ml_bool(ml.ml_getfield(f, 'isReal')):
        tol = chebfun2eps()
        bool = ml.false
        X = ml.ml_dispatch('sample', f)
        X = ml.ml_get(X, ml.ML_COLON)
        if ml.ml_bool(ml.all(ml.ml_ge(X, ml.ml_mtimes(ml.ml_neg(tol), ml.ml_getfield(f, 'vscale'))))):
            bool = ml.true
        elif ml.ml_bool(ml.all(ml.ml_le(X, ml.ml_mtimes(tol, ml.ml_getfield(f, 'vscale'))))):
            bool = ml.true
        if ml.ml_bool(ml.ml_not(bool)):
            ml.error('CHEBFUN:BALLFUN:abs:notSmooth', 'Sign change detected. Unable to represent the result.')
    f = ml.compose(f, ml.abs)
    return f
