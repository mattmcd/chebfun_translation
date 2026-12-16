"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@classicfun/power.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def power(f: Any = _UNSET, b: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    lval = ml.get(f, 'lval')
    rval = ml.get(f, 'rval')
    tol = ml.ml_mtimes(ml.ml_mtimes(1e3, ml.eps), ml.get(f, 'vscale'))
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.any(ml.ml_lt(ml.abs(lval), tol))) or ml.ml_bool(ml.any(ml.ml_lt(ml.abs(rval), tol))))) and ml.ml_bool(ml.ml_not(ml.isa(ml.ml_getfield(f, 'onefun'), 'singfun'))))):
        f = ml.ml_setfield(f, 'onefun', singfun(ml.ml_getfield(f, 'onefun')))
    f = ml.ml_setfield(f, 'onefun', ml.ml_power(ml.ml_getfield(f, 'onefun'), b))
    return f
