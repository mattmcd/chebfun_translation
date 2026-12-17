"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/mat2cell.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mat2cell(f: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    if ml.ml_bool(ml.any(ml.cellfun((lambda v: ml.ml_ne(v, 1)), varargin))):
        ml.error('CHEBFUN:DELTAFUN:mat2cell:inputs', 'DELTAFUN objects are not array-valued, so M and n must equal 1.')
    f = ml.ml_cell((f,))
    return f
