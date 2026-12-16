"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@bndfun/fracInt.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fracInt(f: Any = _UNSET, mu: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    scl = ml.ml_mpower(ml.ml_mrdivide(ml.diff(ml.ml_getfield(f, 'domain')), 2), mu)
    if ml.ml_bool(ml.ml_not(ml.isa(ml.ml_getfield(f, 'onefun'), 'singfun'))):
        f = ml.ml_setfield(f, 'onefun', singfun(ml.ml_getfield(f, 'onefun')))
    f = ml.ml_setfield(f, 'onefun', ml.ml_mtimes(scl, ml.ml_dispatch('fracInt', ml.ml_getfield(f, 'onefun'), mu)))
    return f
