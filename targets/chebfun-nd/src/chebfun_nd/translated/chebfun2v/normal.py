"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/normal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def normal(F: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (F,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    N = ml.ml_empty()
    N = ml.cross(ml.diff(F, 1, 2), ml.diff(F, 1, 1))
    if ml.ml_bool(ml.ml_gt(_nargin, 1)):
        if ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 1), 'unit')):
            if ml.ml_bool(ml.ml_eq(ml.ml_getfield(N, 'nComponents'), 2)):
                r = ml.roots(N)
                if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(r))) or ml.ml_bool(ml.ml_eq(ml.norm(N), 0)))):
                    ml.error('CHEBFUN:CHEBFUN2V:normal:zeroNormal1', 'Normal vector is zero.')
                N = ml.ml_rdivide(N, ml.abs(N))
            elif ml.ml_bool(ml.ml_eq(ml.norm(N), 0)):
                ml.error('CHEBFUN:CHEBFUN2V:normal:zeroNormal2', 'Normal vector is zero')
        else:
            ml.error('CHEBFUN:CHEBFUN2V:normal:badInput', 'Second argument is not recognised.')
    return N
