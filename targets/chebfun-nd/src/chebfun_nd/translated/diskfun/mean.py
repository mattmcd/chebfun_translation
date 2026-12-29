"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/mean.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mean(f: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dim) if _a is not _UNSET])
    s = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        s = chebfun()
        return s
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        dim = 1
    s = ml.sum(f, dim)
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        return s
    elif ml.ml_bool(ml.ml_eq(dim, 2)):
        s = ml.ml_mrdivide(s, ml.ml_mtimes(2, ml.pi))
    else:
        ml.error('CHEBFUN:DISKFUN:mean:dim', 'dim must be 1 or 2.')
    return s
