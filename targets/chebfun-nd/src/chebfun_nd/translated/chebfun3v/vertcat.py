"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3v/vertcat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vertcat(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    if ml.ml_bool((ml.ml_bool(ml.isempty(F)) or ml.ml_bool(ml.isempty(G)))):
        F = chebfun3v()
        return F
    if ml.ml_bool(ml.isa(G, 'double')):
        Fc = ml.ml_getfield(F, 'components')
        dom = ml.ml_getfield(ml.ml_cell_get(Fc, 1), 'domain')
        G = chebfun3(G, ml.ml_getfield(ml.ml_cell_get(Fc, 1), 'domain'))
    elif ml.ml_bool(ml.isa(F, 'double')):
        Gc = ml.ml_getfield(G, 'components')
        dom = ml.ml_getfield(ml.ml_cell_get(Gc, 1), 'domain')
        F = chebfun3(F, ml.ml_getfield(ml.ml_cell_get(Gc, 1), 'domain'))
    elif ml.ml_bool(ml.isa(G, 'chebfun3')):
        if ml.ml_bool(ml.ml_not(ml.ml_dispatch('domainCheck', ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 1), G))):
            ml.error('CHEBFUN:CHEBFUN3V:vertcat:domain', 'Inconsistent domains.')
        dom = ml.ml_getfield(G, 'domain')
    else:
        ml.error('CHEBFUN:CHEBFUN3V:vertcat:notSupported', 'Vertical concatenation of these objects is not supported.')
    if ml.ml_bool(ml.isa(F, 'chebfun3v')):
        op = ml.ml_horzcat(ml.ml_getfield(F, 'components'), ml.ml_cell((G,)))
    else:
        op = ml.ml_horzcat(ml.ml_cell((F,)), ml.ml_getfield(G, 'components'))
    F = chebfun3v(op, dom)
    return F
