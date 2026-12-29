"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/sum.m via matlab-backends (NumPy)."""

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
    n = ml.size(ml.ml_getfield(f, 'values'), 1)
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 1)) and ml.ml_bool(ml.ml_eq(dim, 2)))):
        f = ml.ml_setfield(f, 'values', ml.sum(ml.ml_getfield(f, 'values'), dim))
        f = ml.ml_setfield(f, 'coeffs', ml.sum(ml.ml_getfield(f, 'coeffs'), dim))
        f = ml.ml_setfield(f, 'isReal', ml.all(ml.ml_getfield(f, 'isReal')))
        out = f
        return out
    if ml.ml_bool(ml.isempty(f)):
        out = ml.ml_empty()
    else:
        out = ml.ml_mtimes(2, ml.ml_get(ml.ml_getfield(f, 'coeffs', False), ml.floor(ml.ml_mrdivide(ml.ml_add(n, 2), 2)), ml.ML_COLON))
    out = ml.ml_set_cow(out, ml.real(ml.ml_get(out, ml.ML_COLON, ml.ml_getfield(f, 'isReal'))), ml.ML_COLON, ml.ml_getfield(f, 'isReal'))
    return out
