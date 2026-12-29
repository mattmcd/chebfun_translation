"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/dct.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def dct(u: Any = _UNSET, type: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (u, type) if _a is not _UNSET])
    if u is not _UNSET:
        u = ml.ml_copy(u)
    y = ml.ml_empty()
    v = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        type = 2
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, u)
    n = _out_0
    m = _out_1
    _switch_val = type
    if ml.ml_switch_match(_switch_val, 1):
        u = ml.ml_set_cow(u, ml.ml_mtimes(0.5, ml.ml_get(u, ml.ml_horzcat(1, ml.ml_end(u, 0, 2)), ml.ML_COLON)), ml.ml_horzcat(1, ml.ml_end(u, 0, 2)), ml.ML_COLON)
        y = chebtech2.coeffs2vals(u)
        y = ml.ml_get(y, ml.ml_colon(ml.ml_end(y, 0, 2), 1, ml.ml_neg(1)), ml.ML_COLON)
    elif ml.ml_switch_match(_switch_val, 2):
        y = ml.ml_mtimes(ml.ml_mrdivide(n, 2), chebtech1.vals2coeffs(ml.ml_get(u, ml.ml_colon(ml.ml_end(u, 0, 2), 1, ml.ml_neg(1)), ml.ML_COLON)))
        y = ml.ml_set_cow(y, ml.ml_mtimes(2, ml.ml_get(y, 1, ml.ML_COLON)), 1, ml.ML_COLON)
    elif ml.ml_switch_match(_switch_val, 3):
        u = ml.ml_set_cow(u, ml.ml_mtimes(0.5, ml.ml_get(u, 1, ml.ML_COLON)), 1, ml.ML_COLON)
        y = chebtech1.coeffs2vals(u)
        y = ml.ml_get(y, ml.ml_colon(ml.ml_end(y, 0, 2), 1, ml.ml_neg(1)), ml.ML_COLON)
    elif ml.ml_switch_match(_switch_val, 4):
        v = ml.zeros(ml.ml_mtimes(2, n), m)
        v = ml.ml_set_cow(v, u, ml.ml_colon(2, ml.ml_end(v, 0, 2), 2), ml.ML_COLON)
        y = chebfun.dct(v, 3)
        y = ml.ml_get(y, ml.ml_colon(1, n), ml.ML_COLON)
    elif ml.ml_switch_match(_switch_val, 5):
        y = chebfun.dct(ml.ml_vertcat(ml.ml_mtimes(2, ml.ml_get(u, 1, ml.ML_COLON)), ml.ml_get(u, ml.ml_colon(2, ml.ml_end(u, 0, 2)), ml.ML_COLON), ml.zeros(n, m)), 1)
        y = ml.ml_get(y, ml.ml_colon(1, ml.ml_end(y, 0, 2), 2), ml.ML_COLON)
    elif ml.ml_switch_match(_switch_val, 6):
        y = chebfun.dct(ml.ml_vertcat(u, ml.zeros(ml.ml_sub(n, 1), m)), 2)
        y = ml.ml_get(y, ml.ml_colon(1, ml.ml_end(y, 0, 2), 2), ml.ML_COLON)
    elif ml.ml_switch_match(_switch_val, 7):
        v = ml.zeros(ml.ml_sub(ml.ml_mtimes(2, n), 1), m)
        v = ml.ml_set_cow(v, u, ml.ml_colon(1, ml.ml_end(v, 0, 2), 2), ml.ML_COLON)
        v = ml.ml_set_cow(v, ml.ml_mtimes(2, ml.ml_get(v, 1, ml.ML_COLON)), 1, ml.ML_COLON)
        y = chebfun.dct(v, 3)
        y = ml.ml_get(y, ml.ml_colon(1, n), ml.ML_COLON)
    elif ml.ml_switch_match(_switch_val, 8):
        y = chebfun.dct(ml.ml_vertcat(u, ml.zeros(ml.ml_add(n, 1), m)), 2)
        y = ml.ml_get(y, ml.ml_colon(2, ml.ml_end(y, 0, 2), 2), ml.ML_COLON)
    else:
        ml.error('CHEBEFUN:CHEBFUN:dct:type', 'Unknown DCT type.')
    return y
