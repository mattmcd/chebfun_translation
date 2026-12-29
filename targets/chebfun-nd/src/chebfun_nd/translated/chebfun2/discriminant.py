"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/discriminant.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def discriminant(f: Any = _UNSET, x: Any = _UNSET, y: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f, x, y) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    H = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        H = ml.ml_empty()
        return H
    fxx = ml.diff(f, 2, 2)
    fyy = ml.diff(f, 2, 1)
    fxy = ml.diff(f, ml.ml_horzcat(1, 1))
    if ml.ml_bool(ml.ml_eq(_nargin, 3)):
        fxx = ml.feval(fxx, x, y)
        fxy = ml.feval(fxy, x, y)
        fyy = ml.feval(fyy, x, y)
        H = ml.ml_sub(ml.ml_times(fxx, fyy), ml.ml_power(fxy, 2))
    elif ml.ml_bool(ml.ml_eq(_nargin, 4)):
        g = x
        x = y
        y = ml.ml_cell_get(varargin, 1)
        fxx = ml.feval(fxx, x, y)
        fyy = ml.feval(fxy, x, y)
        fxy = ml.feval(fyy, x, y)
        gx = ml.diff(g, 1, 2)
        gy = ml.diff(g, 1, 1)
        gx = ml.feval(gx, x, y)
        gy = ml.feval(gy, x, y)
        H = ml.ml_add(ml.ml_times(ml.ml_neg(gx), ml.ml_sub(ml.ml_times(gx, fyy), ml.ml_times(gy, fxy))), ml.ml_times(gy, ml.ml_sub(ml.ml_times(gx, fxy), ml.ml_times(gy, fxx))))
    else:
        ml.error('CHEBFUN:CHEBFUN2:discriminant:badInput', 'Invalid input arguments.')
    return H
