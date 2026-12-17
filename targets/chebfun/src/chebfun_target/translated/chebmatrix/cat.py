"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebmatrix/cat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cat(dim: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    C = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        C = ml.ml_vertcat(*(varargin[0] if varargin else ()))
    elif ml.ml_bool(ml.ml_eq(dim, 2)):
        C = ml.ml_horzcat(*(varargin[0] if varargin else ()))
    else:
        ml.error('CHEBFUN:CHEBMATRIX:cat:dim', 'Must concatenate along dimension 1 or 2.')
    return C
