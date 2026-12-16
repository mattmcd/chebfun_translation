"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/chebvals2legcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
cheb2leg = LazySymbol('chebfun_target.translated.cheb2leg', 'cheb2leg')
chebvals2chebcoeffs = LazySymbol('chebfun_target.translated.chebvals2chebcoeffs', 'chebvals2chebcoeffs')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebvals2legcoeffs(v_cheb: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    c_leg = ml.ml_empty()
    v1 = ml.ml_empty()
    v2 = ml.ml_empty()
    v1 = ml.ml_cell()
    v2 = ml.ml_cell()
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(varargin))):
        if ml.ml_bool(ml.isnumeric(ml.ml_cell_get(varargin, k))):
            v1 = ml.ml_cell_set(v1, ml.ml_cell_get(varargin, k), 1)
        elif ml.ml_bool(ml.ischar(ml.ml_cell_get(varargin, k))):
            v2 = ml.ml_cell_set(v2, ml.ml_cell_get(varargin, k), 1)
    c_cheb = chebvals2chebcoeffs(v_cheb, *ml.ml_cell_expand(v1))
    c_leg = cheb2leg(c_cheb, *ml.ml_cell_expand(v2))
    return c_leg
