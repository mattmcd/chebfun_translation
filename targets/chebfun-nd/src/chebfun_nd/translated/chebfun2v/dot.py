"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/dot.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def dot(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    H = ml.ml_empty()
    Fc = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        H = F
        return H
    if ml.ml_bool(ml.isempty(G)):
        H = G
        return H
    nF = ml.ml_getfield(F, 'nComponents')
    nG = ml.ml_getfield(G, 'nComponents')
    if ml.ml_bool(ml.ml_ne(nG, nF)):
        ml.error('CHEBFUN:CHEBFUN2V:dot:components', 'CHEBFUN2V object should have the same number of components.')
    Fc = ml.ml_getfield(F, 'components')
    Gc = ml.ml_getfield(G, 'components')
    for jj in ml.ml_iter(ml.ml_colon(1, nF)):
        Fc = ml.ml_cell_set(Fc, ml.ml_times(ml.ml_cell_get(Fc, jj), ml.ml_cell_get(Gc, jj)), jj)
    H = ml.ml_cell_get(Fc, 1)
    for jj in ml.ml_iter(ml.ml_colon(2, nF)):
        H = ml.ml_add(H, ml.ml_cell_get(Fc, jj))
    return H
