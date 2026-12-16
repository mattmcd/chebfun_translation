"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/cat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cat(dim: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    out = ml.ml_empty()
    if ml.ml_bool(ml.isa(dim, 'chebfun')):
        ml.error('CHEBFUN:CHEBFUN:cat:dim', ml.ml_horzcat('First input to CHEBFUN/CAT must be 1 or 2.\\n', '\\n', ' )\\\\_/(    ChebMeow\\n', ' (o.o)\\n', ' (_|_)_/'))
    elif ml.ml_bool(ml.ml_eq(dim, 1)):
        out = ml.ml_vertcat(*(varargin[0] if varargin else ()))
    elif ml.ml_bool(ml.ml_eq(dim, 2)):
        out = ml.ml_horzcat(*(varargin[0] if varargin else ()))
    else:
        ml.error('CHEBFUN:CHEBFUN:cat:invalidDim', 'CHEBFUN dimension must be 1 or 2.')
    return out
