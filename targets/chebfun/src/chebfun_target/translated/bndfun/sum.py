"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@bndfun/sum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sum(f: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dim) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    out = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 1)) and ml.ml_bool(ml.ml_eq(dim, 2)))):
        f = ml.ml_setfield(f, 'onefun', ml.sum(ml.ml_getfield(f, 'onefun'), dim))
        out = f
        return out
    rescaleFactor = ml.ml_mtimes(0.5, ml.diff(ml.ml_getfield(f, 'domain')))
    out = ml.ml_mtimes(ml.sum(ml.ml_getfield(f, 'onefun')), rescaleFactor)
    return out
