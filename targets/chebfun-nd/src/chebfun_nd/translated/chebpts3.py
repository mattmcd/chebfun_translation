"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/chebpts3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebpts3(nx: Any = _UNSET, ny: Any = _UNSET, nz: Any = _UNSET, dom: Any = _UNSET, kind: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (nx, ny, nz, dom, kind) if _a is not _UNSET])
        xx = ml.ml_empty()
        yy = ml.ml_empty()
        zz = ml.ml_empty()
        if ml.ml_bool(ml.ml_gt(_nargin, 3)):
            dom = ml.ml_transpose(ml.ml_get(dom, ml.ML_COLON))
            if ml.ml_bool(ml.ml_not(ml.all(ml.ml_eq(ml.size(dom), ml.ml_horzcat(1, 6))))):
                ml.error('CHEBFUN:chebpts3:domain', 'Unrecognised domain.')
        else:
            dom = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1)
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            ny = nx
            nz = nx
        if ml.ml_bool(ml.ml_lt(_nargin, 5)):
            kind = 2
        x = chebpts(nx, ml.ml_get(dom, ml.ml_colon(1, 2)), kind)
        y = chebpts(ny, ml.ml_get(dom, ml.ml_colon(3, 4)), kind)
        z = chebpts(nz, ml.ml_get(dom, ml.ml_colon(5, 6)), kind)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, x, y, z)
        xx = _out_0
        yy = _out_1
        zz = _out_2
        return ml.ml_return_n(_nargout, xx, yy, zz)
