"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/innerProduct.m via matlab-backends (NumPy)."""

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
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(f, 'chebtech'))) or ml.ml_bool(ml.ml_not(ml.isa(g, 'chebtech'))))):
        ml.error('CHEBFUN:CHEBTECH:innerProduct:input', 'innerProduct() only operates on two CHEBTECH objects.')
    n = ml.ml_add(ml.length(f), ml.length(g))
    f = ml.ml_dispatch('prolong', f, n)
    g = ml.ml_dispatch('prolong', g, n)
    w = f.quadwts(n)
    fvalues = f.coeffs2vals(ml.ml_getfield(f, 'coeffs'))
    gvalues = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
    out = ml.ml_mtimes(ml.ml_ctranspose(ml.bsxfun(ml.ml_times, ml.ml_transpose(w), fvalues)), gvalues)
    if ml.ml_bool(ml.isequal(f, g)):
        dout = ml.diag(ml.diag(out))
        out = ml.ml_add(ml.ml_sub(out, dout), ml.abs(dout))
    return out
