"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@unbndfun/innerProduct.m via matlab-backends (NumPy)."""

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
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(f, 'unbndfun'))) or ml.ml_bool(ml.ml_not(ml.isa(g, 'unbndfun'))))):
        ml.error('CHEBFUN:UNBNDFUN:innerProduct:input', 'innerProduct() only operates on two UNBNDFUN objects.')
    integrand = ml.ml_times(ml.conj(f), g)
    out = ml.sum(integrand)
    return out
