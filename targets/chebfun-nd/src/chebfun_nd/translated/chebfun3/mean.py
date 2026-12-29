"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/mean.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mean(f: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dim) if _a is not _UNSET])
    s = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        s = chebfun3()
        return s
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        dim = 1
    dom = ml.ml_getfield(f, 'domain')
    s = ml.sum(f, dim)
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        s = ml.ml_mrdivide(s, ml.diff(ml.ml_get(dom, ml.ml_colon(1, 2))))
    elif ml.ml_bool(ml.ml_eq(dim, 2)):
        s = ml.ml_mrdivide(s, ml.diff(ml.ml_get(dom, ml.ml_colon(3, 4))))
    elif ml.ml_bool(ml.ml_eq(dim, 3)):
        s = ml.ml_mrdivide(s, ml.diff(ml.ml_get(dom, ml.ml_colon(5, 6))))
    else:
        ml.error('CHEBFUN:CHEBFUN3:mean:dim', 'dim must be 1, 2, or 3.')
    return s
