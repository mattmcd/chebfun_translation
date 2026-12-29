"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/paduapts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def paduapts(n: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (n, dom) if _a is not _UNSET])
        xy = ml.ml_empty()
        idx = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            dom = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1)
        if ml.ml_bool(ml.ml_eq(n, 0)):
            xy = ml.ml_get(dom, ml.ml_horzcat(1, 3))
            return ml.ml_return_n(_nargout, xy, idx)
        xn1 = chebpts(ml.ml_add(n, 1), ml.ml_get(dom, ml.ml_colon(1, 2)), 2)
        xn2 = chebpts(ml.ml_add(n, 2), ml.ml_get(dom, ml.ml_colon(3, 4)), 2)
        xn1 = ml.ml_get(xn1, ml.ml_colon(ml.ml_end(xn1, 0, 1), 1, ml.ml_neg(1)))
        xn2 = ml.ml_get(xn2, ml.ml_colon(ml.ml_end(xn2, 0, 1), 1, ml.ml_neg(1)))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, xn1, xn2)
        x1 = _out_0
        x2 = _out_1
        idx = ml.ml_true(1, ml.ml_mtimes(ml.ml_add(n, 1), ml.ml_add(n, 2)))
        idx = ml.ml_set_cow(idx, ml.false, ml.ml_colon(1, ml.ml_end(idx, 0, 1), 2))
        if ml.ml_bool(ml.mod(n, 2)):
            idx = ml.reshape(idx, ml.ml_add(n, 2), ml.ml_add(n, 1))
        else:
            idx = ml.ml_transpose(ml.reshape(idx, ml.ml_add(n, 1), ml.ml_add(n, 2)))
        xy = ml.ml_horzcat(ml.ml_get(x1, idx), ml.ml_get(x2, idx))
        return ml.ml_return_n(_nargout, xy, idx)
