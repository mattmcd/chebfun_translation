"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@domain/poly.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def poly(v: Any = _UNSET, d: Any = _UNSET) -> Any:
    if v is not _UNSET:
        v = ml.ml_copy(v)
    f = ml.ml_empty()
    P = ml.ml_empty()
    z = ml.ml_empty()
    if ml.ml_bool(ml.ml_gt(ml.min(ml.size(v)), 1)):
        f = ml.cell(1, ml.size(v, 2))
        for k in ml.ml_iter(ml.ml_colon(1, ml.size(v, 2))):
            f = ml.ml_cell_set(f, ml.ml_dispatch('poly', ml.ml_get(v, ml.ML_COLON, k), d), k)
        f = ml.ml_horzcat(*ml.ml_cell_expand(f))
        return f
    d = ml.double(d)
    N = ml.length(v)
    v = ml.ml_get(v, ml.ml_not(ml.isinf(v)))
    if ml.ml_bool(ml.any(ml.isnan(v))):
        f = chebfun(ml.NaN, d)
        return f
    if ml.ml_bool(ml.ml_eq(N, 0)):
        f = chebfun()
        return f
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(v))
    ignored = _out_0
    j = _out_1
    z = ml.ml_get(v, j)
    v = ml.ml_set_cow(v, ml.ml_empty(), j)
    for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(N, 1))):
        P = ml.zeros(ml.ml_sub(N, k), 1)
        for l in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(N, k))):
            P = ml.ml_set_cow(P, ml.prod(ml.ml_sub(z, ml.ml_get(v, l))), l)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(P))
        ignored = _out_0
        j = _out_1
        z = ml.ml_set_cow(z, ml.ml_get(v, j), ml.ml_add(k, 1))
        v = ml.ml_set_cow(v, ml.ml_empty(), j)
    v = z
    x = chebpts(ml.ml_add(N, 1), d)
    p = ml.ones(ml.ml_add(N, 1), 1)
    for k in ml.ml_iter(ml.ml_colon(1, N)):
        p = ml.ml_times(p, ml.ml_sub(x, ml.ml_get(v, k)))
    f = chebfun(p, d, 'tech', chebtech2)
    return f
