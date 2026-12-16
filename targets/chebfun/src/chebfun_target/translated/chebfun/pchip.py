"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/pchip.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def pchip(x: Any = _UNSET, y: Any = _UNSET, d: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (x, y, d) if _a is not _UNSET])
    f = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        d = ml.ml_get(x, ml.ml_horzcat(1, ml.ml_end(x, 0, 1)))
    if ml.ml_bool(ml.ml_eq(ml.size(x, 1), 1)):
        x = ml.ml_transpose(x)
    breaks = ml.unique(ml.ml_transpose(ml.ml_vertcat(ml.ml_get(d, ml.ML_COLON), ml.ml_get(x, ml.ML_COLON))))
    numInts = ml.ml_sub(ml.numel(breaks), 1)
    xx = chebpts(ml.repmat(4, numInts, 1), breaks, 2)
    if ml.ml_bool(ml.ml_not(ml.any(ml.ml_eq(ml.size(y), ml.size(x))))):
        y = ml.ml_transpose(y)
    if ml.ml_bool(ml.ml_eq(ml.size(y, 2), 1)):
        yy = ml.ml_dispatch('pchip', x, y, xx)
    else:
        yy = ml.ml_transpose(ml.ml_dispatch('pchip', x, ml.ml_transpose(y), xx))
    data = ml.mat2cell(yy, ml.repmat(4, numInts, 1), ml.size(yy, 2))
    f = chebfun(data, breaks, 'chebkind', 2)
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.ml_get(d, 1), ml.ml_get(x, 1))) or ml.ml_bool(ml.ml_lt(ml.ml_get(d, ml.ml_end(d, 0, 1)), ml.ml_get(x, ml.ml_end(x, 0, 1)))))):
        f = ml.ml_dispatch('restrict', f, d)
    return f
