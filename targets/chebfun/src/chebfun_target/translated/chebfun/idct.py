"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/idct.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def idct(u: Any = _UNSET, type: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (u, type) if _a is not _UNSET])
    if u is not _UNSET:
        u = ml.ml_copy(u)
    y = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        type = 2
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, u)
    n = _out_0
    m = _out_1
    _switch_val = type
    if ml.ml_switch_match(_switch_val, 1):
        y = ml.ml_mtimes(ml.ml_mrdivide(2, ml.ml_sub(n, 1)), chebfun.dct(u, 1))
    elif ml.ml_switch_match(_switch_val, 2):
        y = ml.ml_mtimes(ml.ml_mrdivide(2, n), chebfun.dct(u, 3))
    elif ml.ml_switch_match(_switch_val, 3):
        y = ml.ml_mtimes(ml.ml_mrdivide(2, n), chebfun.dct(u, 2))
    elif ml.ml_switch_match(_switch_val, 4):
        y = ml.ml_mtimes(ml.ml_mrdivide(2, n), chebfun.dct(u, 4))
    elif ml.ml_switch_match(_switch_val, 5):
        u = ml.ml_set_cow(u, ml.ml_mrdivide(ml.ml_get(u, 1, ml.ML_COLON), 2), 1, ml.ML_COLON)
        y = ml.ml_mtimes(ml.ml_mrdivide(4, ml.ml_sub(ml.ml_mtimes(2, n), 1)), chebfun.dct(u, 5))
        y = ml.ml_set_cow(y, ml.ml_mrdivide(ml.ml_get(y, 1, ml.ML_COLON), 2), 1, ml.ML_COLON)
    elif ml.ml_switch_match(_switch_val, 6):
        u = ml.ml_set_cow(u, ml.ml_mrdivide(ml.ml_get(u, 1, ml.ML_COLON), 2), 1, ml.ML_COLON)
        y = ml.ml_mtimes(ml.ml_mrdivide(4, ml.ml_sub(ml.ml_mtimes(2, n), 1)), chebfun.dct(u, 7))
        y = ml.ml_set_cow(y, ml.ml_mrdivide(ml.ml_get(y, ml.ml_end(y, 0, 2), ml.ML_COLON), 2), ml.ml_end(y, 0, 2), ml.ML_COLON)
    elif ml.ml_switch_match(_switch_val, 7):
        u = ml.ml_set_cow(u, ml.ml_mrdivide(ml.ml_get(u, ml.ml_end(u, 0, 2), ml.ML_COLON), 2), ml.ml_end(u, 0, 2), ml.ML_COLON)
        y = ml.ml_mtimes(ml.ml_mrdivide(4, ml.ml_sub(ml.ml_mtimes(2, n), 1)), chebfun.dct(u, 6))
        y = ml.ml_set_cow(y, ml.ml_mrdivide(ml.ml_get(y, 1, ml.ML_COLON), 2), 1, ml.ML_COLON)
    elif ml.ml_switch_match(_switch_val, 8):
        y = ml.ml_mtimes(ml.ml_mrdivide(4, ml.ml_add(ml.ml_mtimes(2, n), 1)), chebfun.dct(u, 8))
    else:
        ml.error('CHEBEFUN:CHEBFUN:idct:type', 'Unknown IDCT type.')
    return y
