"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/times.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def times(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    if ml.ml_bool(ml.isa(g, 'ballfunv')):
        h = ml.ml_times(g, f)
    else:
        Sf = ml.size(f)
        Sg = ml.size(g)
        S = ml.ml_add(Sf, Sg)
        F = ml.ml_dispatch('coeffs3', f, ml.ml_get(S, 1), ml.ml_get(S, 2), ml.ml_get(S, 3))
        G = ml.ml_dispatch('coeffs3', g, ml.ml_get(S, 1), ml.ml_get(S, 2), ml.ml_get(S, 3))
        Fvals = ballfun.coeffs2vals(F)
        Gvals = ballfun.coeffs2vals(G)
        H = ballfun.vals2coeffs(ml.ml_times(Fvals, Gvals))
        h = ballfun(H, 'coeffs')
    return h
