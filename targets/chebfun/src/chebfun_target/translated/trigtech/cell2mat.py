"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/cell2mat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cell2mat(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    g = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.ml_eq(ml.numel(f), 1)))):
        g = f
        return g
    values = ml.ml_cell((ml.ml_getfield(f, 'values'),))
    lengths = ml.cellfun((lambda x: ml.size(x, 1)), values)
    minlength = ml.min(lengths)
    maxlength = ml.max(lengths)
    if ml.ml_bool(ml.ml_ne(minlength, maxlength)):
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
            f = ml.ml_set_cow(f, ml.ml_dispatch('prolong', ml.ml_get(f, k), maxlength), k)
        values = ml.ml_cell((ml.ml_getfield(f, 'values'),))
    g = f.make()
    g = ml.ml_setfield(g, 'ishappy', ml.min(ml.ml_array(ml.ml_getfield(f, 'ishappy'))))
    g = ml.ml_setfield(g, 'values', ml.cell2mat(values))
    g = ml.ml_setfield(g, 'coeffs', ml.ml_array(ml.ml_getfield(f, 'coeffs')))
    g = ml.ml_setfield(g, 'isReal', ml.ml_array(ml.ml_getfield(f, 'isReal')))
    return g
