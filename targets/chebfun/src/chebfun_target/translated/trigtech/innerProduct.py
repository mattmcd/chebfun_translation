"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/innerProduct.m via matlab-backends (NumPy)."""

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
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(f, 'trigtech'))) or ml.ml_bool(ml.ml_not(ml.isa(g, 'trigtech'))))):
        ml.error('CHEBFUN:TRIGTECH:innerProduct:input', 'innerProduct() only operates on two TRIGTECH objects.')
    n = ml.ml_add(ml.length(f), ml.length(g))
    f = ml.ml_dispatch('prolong', f, n)
    g = ml.ml_dispatch('prolong', g, n)
    w = f.quadwts(n)
    out = ml.ml_mtimes(ml.ml_ctranspose(ml.bsxfun(ml.ml_times, ml.ml_transpose(w), ml.ml_getfield(f, 'values'))), ml.ml_getfield(g, 'values'))
    id = ml.logical(ml.ml_mtimes(ml.ml_ctranspose(ml.double(ml.ml_getfield(f, 'isReal'))), ml.double(ml.ml_getfield(g, 'isReal'))))
    out = ml.ml_set_cow(out, ml.real(ml.ml_get(out, id)), id)
    if ml.ml_bool(ml.isequal(f, g)):
        dout = ml.diag(ml.diag(out))
        out = ml.ml_add(ml.ml_sub(out, dout), ml.abs(dout))
    return out
