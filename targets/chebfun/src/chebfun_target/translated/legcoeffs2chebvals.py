"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/legcoeffs2chebvals.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcoeffs2chebvals = LazySymbol('chebfun_target.translated.chebcoeffs2chebvals', 'chebcoeffs2chebvals')
leg2cheb = LazySymbol('chebfun_target.translated.leg2cheb', 'leg2cheb')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def legcoeffs2chebvals(c_leg: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    v_cheb = ml.ml_empty()
    v1 = ml.ml_empty()
    v2 = ml.ml_empty()
    v1 = ml.ml_cell()
    v2 = ml.ml_cell()
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(varargin))):
        if ml.ml_bool(ml.isnumeric(ml.ml_cell_get(varargin, k))):
            v1 = ml.ml_cell_set(v1, ml.ml_cell_get(varargin, k), 1)
        elif ml.ml_bool(ml.ischar(ml.ml_cell_get(varargin, k))):
            v2 = ml.ml_cell_set(v2, ml.ml_cell_get(varargin, k), 1)
    c_cheb = leg2cheb(c_leg, *ml.ml_cell_expand(v2))
    v_cheb = chebcoeffs2chebvals(c_cheb, *ml.ml_cell_expand(v1))
    return v_cheb
