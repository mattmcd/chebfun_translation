"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/norm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def norm(f: Any = _UNSET) -> Any:
    nm = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        nm = ml.ml_empty()
        return nm
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, f)
    m = _out_0
    n = _out_1
    p = _out_2
    F = ml.ml_dispatch('coeffs3', f, ml.ml_mtimes(2, m), ml.ml_mtimes(2, n), ml.ml_mtimes(2, p))
    Vals = ballfun.coeffs2vals(F)
    G = ml.ml_times(Vals, ml.conj(Vals))
    g = ballfun.vals2coeffs(G)
    g = ballfun(g, 'coeffs')
    nm = ml.sqrt(ml.abs(ml.ml_dispatch('sum3', g)))
    return nm
