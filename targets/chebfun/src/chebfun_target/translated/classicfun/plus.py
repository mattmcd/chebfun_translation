"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@classicfun/plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def plus(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if g is not _UNSET:
        g = ml.ml_copy(g)
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        f = ml.ml_empty()
    elif ml.ml_bool(ml.isa(g, 'double')):
        f = ml.ml_setfield(f, 'onefun', ml.ml_add(ml.ml_getfield(f, 'onefun'), g))
    elif ml.ml_bool(ml.isa(f, 'double')):
        g = ml.ml_setfield(g, 'onefun', ml.ml_add(ml.ml_getfield(g, 'onefun'), f))
        f = g
    else:
        f = ml.ml_setfield(f, 'onefun', ml.ml_add(ml.ml_getfield(f, 'onefun'), ml.ml_getfield(g, 'onefun')))
    return f
