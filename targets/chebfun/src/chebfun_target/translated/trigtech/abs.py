"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/abs.m via matlab-backends (NumPy)."""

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
        f = ml.ml_setfield(f, 'values', ml.abs(ml.ml_getfield(f, 'values')))
        f = ml.ml_setfield(f, 'coeffs', f.vals2coeffs(ml.ml_getfield(f, 'values')))
        f = ml.ml_setfield(f, 'isReal', ml.ml_true(1, ml.size(ml.ml_getfield(f, 'coeffs'), 2)))
    else:
        f = ml.compose(f, ml.abs, ml.ml_empty(), *(varargin[0] if varargin else ()))
    return f
