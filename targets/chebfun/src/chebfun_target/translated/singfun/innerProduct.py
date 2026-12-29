"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/innerProduct.m via matlab-backends (NumPy)."""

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
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(f, 'onefun'))) or ml.ml_bool(ml.ml_not(ml.isa(g, 'onefun'))))):
        ml.error('CHEBFUN:SINGFUN:innerProduct:input', 'innerProduct() only operates on two ONEFUN objects.')
    m = ml.size(f, 2)
    n = ml.size(g, 2)
    cf = ml.conj(f)
    out = ml.zeros(m, n)
    for j in ml.ml_iter(ml.ml_colon(1, m)):
        fj = ml.ml_dispatch('extractColumns', cf, j)
        for k in ml.ml_iter(ml.ml_colon(1, n)):
            gk = ml.ml_dispatch('extractColumns', g, k)
            out = ml.ml_set_cow(out, ml.sum(ml.ml_times(fj, gk)), j, k)
    return out
