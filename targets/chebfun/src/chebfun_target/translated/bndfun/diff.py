"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@bndfun/diff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diff(f: Any = _UNSET, k: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, k, dim) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(k)))):
        k = 1
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        dim = 1
    rescaleFactork = ml.ml_mpower(ml.ml_mtimes(0.5, ml.diff(ml.ml_getfield(f, 'domain'))), k)
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        f = ml.ml_setfield(f, 'onefun', ml.ml_mrdivide(ml.diff(ml.ml_getfield(f, 'onefun'), k, dim), rescaleFactork))
    else:
        f = ml.ml_setfield(f, 'onefun', ml.diff(ml.ml_getfield(f, 'onefun'), k, dim))
    return f
