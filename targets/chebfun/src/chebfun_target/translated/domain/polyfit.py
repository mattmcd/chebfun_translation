"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@domain/polyfit.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def polyfit(x: Any = _UNSET, y: Any = _UNSET, n: Any = _UNSET, d: Any = _UNSET) -> Any:
    f = ml.ml_empty()
    Tx = ml.ml_empty()
    d = ml.double(d)
    d = ml.ml_get(d, ml.ml_horzcat(1, ml.ml_end(d, 0, 1)))
    if ml.ml_bool(ml.ml_gt(ml.size(x, 2), 1)):
        if ml.ml_bool(ml.ml_gt(ml.size(x, 1), 1)):
            ml.error('CHEBFUN:DOMAIN:polyfit:xIn', 'X should be a real-valued column vector')
        x = ml.ml_transpose(x)
    if ml.ml_bool(ml.ml_ne(ml.size(y, 1), ml.size(x, 1))):
        if ml.ml_bool(ml.ml_ne(ml.size(y, 2), ml.size(x, 1))):
            ml.error('CHEBFUN:DOMAIN:polyfit:xIn', 'X and Y vectors must be the same size.')
        y = ml.ml_transpose(y)
    m = ml.ml_sub(ml.numel(x), 1)
    Tx = ml.zeros(ml.ml_add(m, 1), ml.ml_add(n, 1))
    Tx = ml.ml_set_cow(Tx, ml.ones(ml.ml_add(m, 1), 1), ml.ML_COLON, 1)
    x_map = ml.ml_sub(ml.ml_mrdivide(ml.ml_mtimes(2, ml.ml_sub(x, ml.ml_get(d, 1))), ml.ml_sub(ml.ml_get(d, 2), ml.ml_get(d, 1))), 1)
    Tx = ml.ml_set_cow(Tx, x_map, ml.ML_COLON, 2)
    for k in ml.ml_iter(ml.ml_colon(2, n)):
        Tx = ml.ml_set_cow(Tx, ml.ml_sub(ml.ml_times(ml.ml_mtimes(2, x_map), ml.ml_get(Tx, ml.ML_COLON, k)), ml.ml_get(Tx, ml.ML_COLON, ml.ml_sub(k, 1))), ml.ML_COLON, ml.ml_add(k, 1))
    c = ml.ml_mldivide(Tx, y)
    f = chebfun(c, d, 'coeffs')
    return f
