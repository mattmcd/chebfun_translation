"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/isequal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isequal(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) and ml.ml_bool(ml.isempty(g)))):
        out = ml.true
        return out
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.ml_dispatch('domainCheck', f, g))) or ml.ml_bool(ml.ml_ne(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed'), ml.ml_getfield(ml.ml_get(g, 1), 'isTransposed'))))) or ml.ml_bool(ml.ml_ne(ml.ml_dispatch('numColumns', f), ml.ml_dispatch('numColumns', g))))):
        out = ml.false
        return out
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(f), 1)) and ml.ml_bool(ml.ml_eq(ml.numel(g), 1)))):
        out = columnIsequal(f, g)
    else:
        f = ml.mat2cell(f)
        g = ml.mat2cell(g)
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
            out = columnIsequal(ml.ml_cell_get(f, k), ml.ml_cell_get(g, k))
            if ml.ml_bool(ml.ml_not(out)):
                break
    return out

def columnIsequal(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.ml_ne(ml.numel(ml.ml_getfield(f, 'funs')), ml.numel(ml.ml_getfield(g, 'funs')))):
        out = ml.false
        return out
    tol = ml.ml_mtimes(1e1, ml.eps)
    if ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_sub(ml.ml_get(ml.ml_getfield(f, 'pointValues', False), ml.ML_COLON), ml.ml_get(ml.ml_getfield(g, 'pointValues', False), ml.ML_COLON)), ml.inf), tol)):
        out = ml.false
        return out
    for j in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(f, 'funs')))):
        if ml.ml_bool(ml.ml_not(ml.isequal(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), j), ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), j)))):
            out = ml.false
            return out
    out = ml.true
    return out
