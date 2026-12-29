"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/spherefun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
_cls_spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def spherefun(f: Any = _UNSET, r: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, r) if _a is not _UNSET])
    g = ml.ml_empty()
    G = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        g = _cls_spherefun()
        return g
    F = ml.ml_getfield(f, 'coeffs')
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, f)
    n = _out_1
    p = _out_2
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        r = 1
    G = ml.zeros(1, n, p)
    for i in ml.ml_iter(ml.ml_colon(1, p)):
        G = ml.ml_set_cow(G, clenshaw_vec(r, ml.ml_get(F, ml.ML_COLON, ml.ML_COLON, i)), ml.ML_COLON, ml.ML_COLON, i)
    G = ml.reshape(G, n, p)
    g = _cls_spherefun.coeffs2spherefun(ml.ml_transpose(G))
    return g

def clenshaw_vec(x: Any = _UNSET, c: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    x = ml.repmat(ml.ml_get(x, ml.ML_COLON), 1, ml.size(c, 2))
    bk1 = ml.zeros(ml.size(x, 1), ml.size(c, 2))
    bk2 = bk1
    e = ml.ones(ml.size(x, 1), 1)
    x = ml.ml_mtimes(2, x)
    n = ml.ml_sub(ml.size(c, 1), 1)
    for k in ml.ml_iter(ml.ml_colon(ml.ml_add(n, 1), 3, ml.ml_neg(2))):
        bk2 = ml.ml_sub(ml.ml_add(ml.ml_mtimes(e, ml.ml_get(c, k, ml.ML_COLON)), ml.ml_times(x, bk1)), bk2)
        bk1 = ml.ml_sub(ml.ml_add(ml.ml_mtimes(e, ml.ml_get(c, ml.ml_sub(k, 1), ml.ML_COLON)), ml.ml_times(x, bk2)), bk1)
    if ml.ml_bool(ml.mod(n, 2)):
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.deal, ml.ml_sub(ml.ml_add(ml.ml_mtimes(e, ml.ml_get(c, 2, ml.ML_COLON)), ml.ml_times(x, bk1)), bk2), bk1)
        bk1 = _out_0
        bk2 = _out_1
    y = ml.ml_sub(ml.ml_add(ml.ml_mtimes(e, ml.ml_get(c, 1, ml.ML_COLON)), ml.ml_times(ml.ml_mtimes(0.5, x), bk1)), bk2)
    return y
