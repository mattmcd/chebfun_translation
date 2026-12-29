"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/times.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def times(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if g is not _UNSET:
        g = ml.ml_copy(g)
    h = ml.ml_empty()
    if ml.ml_bool(ml.isa(f, 'separableApprox')):
        if ml.ml_bool(ml.isa(g, 'double')):
            h = ml.ml_mtimes(f, g)
        elif ml.ml_bool(ml.isa(g, 'separableApprox')):
            bol = ml.ml_dispatch('domainCheck', f, g)
            if ml.ml_bool(bol):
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
                elif ml.ml_bool(ml.ml_eq(ml.length(g), 1)):
                    h = ml.ml_times(g, f)
                else:
                    h = ml.compose(f, ml.ml_times, g)
            else:
                ml.error('CHEBFUN:SEPARABLEAPPROX:times:domain', 'Inconsistent domains')
        else:
            ml.error('CHEBFUN:SEPARABLEAPPROX:times:unknown', ml.ml_horzcat("Undefined function 'mtimes' for input arguments of type %s ", 'and %s.'), ml.class_(f), ml.class_(g))
    else:
        h = ml.ml_times(g, f)
    return h
