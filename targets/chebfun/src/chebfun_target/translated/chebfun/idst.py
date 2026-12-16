"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/idst.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def idst(u: Any = _UNSET, type: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (u, type) if _a is not _UNSET])
    y = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        type = 1
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, u)
    n = _out_0
    m = _out_1
    _switch_val = type
    if ml.ml_switch_match(_switch_val, 1):
        y = ml.ml_mtimes(ml.ml_mrdivide(2, ml.ml_add(n, 1)), chebfun.dst(u, 1))
    elif ml.ml_switch_match(_switch_val, 2):
        y = ml.ml_mtimes(ml.ml_mrdivide(2, n), chebfun.dst(u, 3))
    elif ml.ml_switch_match(_switch_val, 3):
        y = ml.ml_mtimes(ml.ml_mrdivide(2, n), chebfun.dst(u, 2))
    elif ml.ml_switch_match(_switch_val, 4):
        y = ml.ml_mtimes(ml.ml_mrdivide(2, n), chebfun.dst(u, 4))
    elif ml.ml_switch_match(_switch_val, 5):
        y = ml.ml_mtimes(ml.ml_mrdivide(4, ml.ml_add(ml.ml_mtimes(2, n), 1)), chebfun.dst(u, 5))
    elif ml.ml_switch_match(_switch_val, 6):
        y = ml.ml_mtimes(ml.ml_mrdivide(4, ml.ml_add(ml.ml_mtimes(2, n), 1)), chebfun.dst(u, 7))
    elif ml.ml_switch_match(_switch_val, 7):
        y = ml.ml_mtimes(ml.ml_mrdivide(4, ml.ml_add(ml.ml_mtimes(2, n), 1)), chebfun.dst(u, 6))
    elif ml.ml_switch_match(_switch_val, 8):
        ml.error('CHEBFUN:CHEBFUN:IDST:EIGHT', 'Not implemented')
    else:
        ml.error('CHEBFUN:CHEBFUN:idct:type', 'Unknown IDST type.')
    return y
