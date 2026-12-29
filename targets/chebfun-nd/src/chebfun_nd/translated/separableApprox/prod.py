"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/prod.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def prod(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    v = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        dim = 1
    else:
        dim = ml.ml_cell_get(varargin, 1)
    if ml.ml_bool(ml.ml_ne(ml.numel(dim), 1)):
        ml.error('CHEBFUN:SEPARABLEAPPROX:prod:dim', 'DIM should be either 1 or 2.')
    v = ml.exp(ml.sum(ml.log(f), dim))
    return v
