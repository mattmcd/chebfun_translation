"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/integral.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def integral(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    I = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        I = ml.integral2(f)
    else:
        if ml.ml_bool(ml.ml_not(ml.isa(ml.ml_cell_get(varargin, 1), 'chebfun'))):
            I = ml.integral2(f, *(varargin[0] if varargin else ()))
        else:
            c = ml.ml_cell_get(varargin, 1)
            I = ml.sum(ml.ml_times(ml.compose(c, f), ml.abs(ml.diff(c))))
    return I
