"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/poisson.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def poisson(f: Any = _UNSET, bc: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, bc, m, n) if _a is not _UNSET])
    u = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 4)):
        n = m
    u = diskfun.helmholtz(f, 0, bc, m, n)
    return u
