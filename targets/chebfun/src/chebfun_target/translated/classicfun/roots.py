"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@classicfun/roots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def roots(f: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    r = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        r = ml.ml_empty()
        return r
    onefunRoots = ml.roots(ml.ml_getfield(f, 'onefun'), *(varargin[0] if varargin else ()))
    r = ml.ml_get(ml.ml_getfield(ml.ml_getfield(f, 'mapping'), 'For', False), onefunRoots)
    return r
