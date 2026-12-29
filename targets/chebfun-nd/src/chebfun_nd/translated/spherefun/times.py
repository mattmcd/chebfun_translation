"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/times.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
separableApprox = LazySymbol('chebfun_nd.translated.separableApprox._class', 'separableApprox')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def times(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if g is not _UNSET:
        g = ml.ml_copy(g)
    h = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isa(f, 'spherefun')) and ml.ml_bool(ml.isa(g, 'spherefun')))):
        if ml.ml_bool(ml.ml_eq(ml.length(f), 1)):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
            C = _out_0
            D = _out_1
            R = _out_2
            h = g
            onesForC = ml.ml_mtimes(ml.sqrt(ml.abs(D)), ml.ones(1, ml.length(g)))
            onesForR = ml.ml_mtimes(ml.sign(D), onesForC)
            h = ml.ml_setfield(h, 'cols', ml.ml_times(ml.ml_mtimes(C, onesForC), ml.ml_getfield(g, 'cols')))
            h = ml.ml_setfield(h, 'rows', ml.ml_times(ml.ml_mtimes(R, onesForR), ml.ml_getfield(g, 'rows')))
            if ml.ml_bool(ml.isempty(ml.ml_getfield(f, 'idxPlus'))):
                h = ml.ml_setfield(h, 'idxMinus', ml.ml_getfield(g, 'idxPlus'))
                h = ml.ml_setfield(h, 'idxPlus', ml.ml_getfield(g, 'idxMinus'))
            h = ml.ml_setfield(h, 'nonZeroPoles', ml.ml_and(ml.ml_getfield(f, 'nonZeroPoles'), ml.ml_getfield(g, 'nonZeroPoles')))
        elif ml.ml_bool(ml.ml_eq(ml.length(g), 1)):
            h = ml.ml_times(g, f)
        else:
            h = separableApprox.times(f, g)
    else:
        h = separableApprox.times(f, g)
    return h
