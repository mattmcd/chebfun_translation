"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/dst.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def dst(u: Any = _UNSET, type: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (u, type) if _a is not _UNSET])
    if u is not _UNSET:
        u = ml.ml_copy(u)
    y = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        type = 1
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, u)
    n = _out_0
    m = _out_1
    _switch_val = type
    if ml.ml_switch_match(_switch_val, 1):
        Z = ml.zeros(1, m)
        y = ml.fft(ml.ml_vertcat(Z, u, Z, ml.ml_neg(ml.ml_get(u, ml.ml_colon(ml.ml_end(u, 0, 2), 1, ml.ml_neg(1)), ml.ML_COLON))))
        y = ml.ml_mtimes(ml.ml_neg(1j), ml.ml_mrdivide(ml.ml_get(y, ml.ml_colon(ml.ml_add(ml.ml_mtimes(2, n), 2), ml.ml_add(n, 3), ml.ml_neg(1)), ml.ML_COLON), 2))
        if ml.ml_bool(ml.isreal(u)):
            y = ml.real(y)
        elif ml.ml_bool(ml.isreal(ml.ml_mtimes(1j, u))):
            y = ml.imag(y)
    elif ml.ml_switch_match(_switch_val, 2):
        u = ml.ml_set_cow(u, ml.ml_neg(ml.ml_get(u, ml.ml_colon(1, ml.ml_end(u, 0, 2), 2), ml.ML_COLON)), ml.ml_colon(1, ml.ml_end(u, 0, 2), 2), ml.ML_COLON)
        y = chebfun.dct(ml.ml_get(u, ml.ml_colon(ml.ml_end(u, 0, 2), 1, ml.ml_neg(1)), ml.ML_COLON), 2)
        y = ml.ml_set_cow(y, ml.ml_neg(ml.ml_get(y, ml.ml_colon(1, ml.ml_end(y, 0, 2), 2), ml.ML_COLON)), ml.ml_colon(1, ml.ml_end(y, 0, 2), 2), ml.ML_COLON)
        y = ml.ml_get(y, ml.ml_colon(ml.ml_end(y, 0, 2), 1, ml.ml_neg(1)), ml.ML_COLON)
    elif ml.ml_switch_match(_switch_val, 3):
        u = ml.ml_set_cow(u, ml.ml_neg(ml.ml_get(u, ml.ml_colon(1, ml.ml_end(u, 0, 2), 2), ml.ML_COLON)), ml.ml_colon(1, ml.ml_end(u, 0, 2), 2), ml.ML_COLON)
        y = chebfun.dct(ml.ml_get(u, ml.ml_colon(ml.ml_end(u, 0, 2), 1, ml.ml_neg(1)), ml.ML_COLON), 3)
        y = ml.ml_set_cow(y, ml.ml_neg(ml.ml_get(y, ml.ml_colon(1, ml.ml_end(y, 0, 2), 2), ml.ML_COLON)), ml.ml_colon(1, ml.ml_end(y, 0, 2), 2), ml.ML_COLON)
        y = ml.ml_get(y, ml.ml_colon(ml.ml_end(y, 0, 2), 1, ml.ml_neg(1)), ml.ML_COLON)
    elif ml.ml_switch_match(_switch_val, 4):
        y = chebfun.dct(ml.ml_get(u, ml.ml_colon(ml.ml_end(u, 0, 2), 1, ml.ml_neg(1)), ml.ML_COLON), 4)
        y = ml.ml_set_cow(y, ml.ml_neg(ml.ml_get(y, ml.ml_colon(2, ml.ml_end(y, 0, 2), 2), ml.ML_COLON)), ml.ml_colon(2, ml.ml_end(y, 0, 2), 2), ml.ML_COLON)
    elif ml.ml_switch_match(_switch_val, 5):
        y = chebfun.dst(ml.ml_vertcat(u, ml.zeros(n, m)), 1)
        y = ml.ml_get(y, ml.ml_colon(2, ml.ml_end(y, 0, 2), 2), ml.ML_COLON)
    elif ml.ml_switch_match(_switch_val, 6):
        y = ml.zeros(ml.ml_mtimes(2, n), m)
        y = ml.ml_set_cow(y, u, ml.ml_colon(1, ml.ml_end(y, 0, 2), 2), ml.ML_COLON)
        y = chebfun.dst(y, 1)
        y = ml.ml_get(y, ml.ml_colon(1, n), ml.ML_COLON)
    elif ml.ml_switch_match(_switch_val, 7):
        y = chebfun.dst(ml.ml_vertcat(u, ml.zeros(n, m)), 1)
        y = ml.ml_get(y, ml.ml_colon(1, ml.ml_end(y, 0, 2), 2), ml.ML_COLON)
    elif ml.ml_switch_match(_switch_val, 8):
        y = chebfun.dst(ml.ml_vertcat(u, ml.zeros(ml.ml_add(n, 1), m)), 2)
        y = ml.ml_get(y, ml.ml_colon(1, ml.ml_mtimes(2, n), 2), ml.ML_COLON)
    else:
        ml.error('CHEBEFUN:CHEBFUN:dct:type', 'Unknown DST type.')
    return y
