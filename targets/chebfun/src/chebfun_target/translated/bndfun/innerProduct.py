"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@bndfun/innerProduct.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def innerProduct(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        out = ml.ml_empty()
        return out
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(f, 'bndfun'))) or ml.ml_bool(ml.ml_not(ml.isa(g, 'bndfun'))))):
        ml.error('CHEBFUN:BNDFUN:innerProduct:input', 'innerProduct() only operates on two BNDFUN objects.')
    rescaleFactor = ml.ml_mtimes(0.5, ml.diff(ml.ml_getfield(f, 'domain')))
    out = ml.ml_mtimes(ml.ml_dispatch('innerProduct', ml.ml_getfield(f, 'onefun'), ml.ml_getfield(g, 'onefun')), rescaleFactor)
    return out
