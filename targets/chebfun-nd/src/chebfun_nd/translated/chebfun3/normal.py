"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/normal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def normal(F: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (F,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    N = ml.ml_empty()
    N = ml.ml_dispatch('grad', F)
    if ml.ml_bool(ml.ml_gt(_nargin, 1)):
        if ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 1), 'unit')):
            nrm = ml.norm(N)
            if ml.ml_bool(ml.ml_eq(nrm, 0)):
                ml.error('CHEBFUN:CHEBFUN3:normal:zeroNormal', 'Normal vector is zero')
            else:
                N = ml.ml_rdivide(N, nrm)
    return N
