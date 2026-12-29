"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/chebpts2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
_root_chebpts2 = LazySymbol('chebfun_nd.translated.chebpts2', 'chebpts2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebpts2(nx: Any = _UNSET, ny: Any = _UNSET, D: Any = _UNSET, kind: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (nx, ny, D, kind) if _a is not _UNSET])
        xx = ml.ml_empty()
        yy = ml.ml_empty()
        if ml.ml_bool(ml.ml_gt(_nargin, 2)):
            D = ml.ml_transpose(ml.ml_get(D, ml.ML_COLON))
            if ml.ml_bool(ml.ml_not(ml.all(ml.ml_eq(ml.size(D), ml.ml_horzcat(1, 4))))):
                ml.error('CHEBFUN:CHEBFUN2:chebpts2:domain', 'Unrecognised domain.')
        else:
            D = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1)
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            ny = nx
        if ml.ml_bool(ml.ml_lt(_nargin, 4)):
            kind = 2
        x = chebpts(nx, ml.ml_get(D, ml.ml_colon(1, 2)), kind)
        y = chebpts(ny, ml.ml_get(D, ml.ml_colon(3, 4)), kind)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
        xx = _out_0
        yy = _out_1
        return ml.ml_return_n(_nargout, xx, yy)
