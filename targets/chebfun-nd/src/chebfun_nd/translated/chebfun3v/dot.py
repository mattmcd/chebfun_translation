"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3v/dot.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def dot(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    f = ml.ml_empty()
    Fc = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(F)) or ml.ml_bool(ml.isempty(G)))):
        f = chebfun3()
        return f
    nF = ml.ml_getfield(F, 'nComponents')
    nG = ml.ml_getfield(G, 'nComponents')
    if ml.ml_bool(ml.ml_ne(nG, nF)):
        ml.error('CHEBFUN:CHEBFUN3V:dot:components', 'CHEBFUN3V objects should have the same number of components.')
    Fc = ml.ml_getfield(F, 'components')
    Gc = ml.ml_getfield(G, 'components')
    for jj in ml.ml_iter(ml.ml_colon(1, nF)):
        Fc = ml.ml_cell_set(Fc, ml.ml_times(ml.conj(ml.ml_cell_get(Fc, jj)), ml.ml_cell_get(Gc, jj)), jj)
    f = chebfun3(0, ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(G, 'components', False), 1), 'domain'))
    for jj in ml.ml_iter(ml.ml_colon(1, nF)):
        f = ml.ml_add(f, ml.ml_cell_get(Fc, jj))
    return f
