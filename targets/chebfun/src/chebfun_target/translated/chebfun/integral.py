"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/integral.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def integral(f: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f, a, b) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    I = ml.ml_empty()
    if ml.ml_bool(ml.ml_gt(_nargin, 3)):
        ml.warning('CHEBFUN:CHEBFUN:integral:nargin', 'Too many input arguments.')
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        I = ml.sum(f)
    else:
        I = ml.sum(f, a, b)
    return I
