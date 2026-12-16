"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/size.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def size(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        size1 = ml.ml_empty()
        size2 = ml.ml_empty()
        size1 = ml.size(ml.ml_getfield(f, 'smoothPart'), *(varargin[0] if varargin else ()))
        if ml.ml_bool(ml.ml_eq(_nargout, 2)):
            size2 = ml.ml_get(size1, 2)
            size1 = ml.ml_get(size1, 1)
        return ml.ml_return_n(_nargout, size1, size2)
