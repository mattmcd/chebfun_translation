"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@unbndfun/diff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
onefun = LazySymbol('chebfun_target.translated.onefun._class', 'onefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diff(f: Any = _UNSET, k: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, k, dim) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    invDer = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(k)))):
        k = 1
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 3)) and ml.ml_bool(ml.ml_eq(dim, 2)))):
        f = ml.ml_setfield(f, 'onefun', ml.diff(ml.ml_getfield(f, 'onefun'), k, 2))
    else:
        invDer = f
        invDer = ml.ml_setfield(invDer, 'onefun', onefun.constructor((lambda f=f: (lambda x: ml.ml_rdivide(1, ml.ml_get(ml.ml_getfield(ml.ml_getfield(f, 'mapping'), 'Der', False), x))))()))
        for j in ml.ml_iter(ml.ml_colon(1, k)):
            f = ml.ml_setfield(f, 'onefun', ml.diff(ml.ml_getfield(f, 'onefun')))
            f = ml.ml_times(f, invDer)
    return f
