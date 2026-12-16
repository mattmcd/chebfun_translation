"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/abs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def abs(f: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool((ml.ml_bool(ml.isreal(f)) or ml.ml_bool(ml.isreal(ml.ml_mtimes(1j, f))))):
        values = f.coeffs2vals(ml.ml_getfield(f, 'coeffs'))
        values = ml.abs(values)
        f = ml.ml_setfield(f, 'coeffs', f.vals2coeffs(values))
    else:
        f = ml.compose(f, ml.abs, ml.ml_empty(), ml.ml_empty(), *(varargin[0] if varargin else ()))
    return f
