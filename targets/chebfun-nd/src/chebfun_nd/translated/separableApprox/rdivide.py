"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/rdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def rdivide(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        h = f
        return h
    elif ml.ml_bool(ml.isempty(g)):
        h = g
        return h
    if ml.ml_bool((ml.ml_bool(ml.isa(f, 'separableApprox')) and ml.ml_bool(ml.isa(g, 'separableApprox')))):
        if ml.ml_bool(ml.ml_not(ml.ml_dispatch('domainCheck', f, g))):
            ml.error('CHEBFUN:SEPARABLEAPPROX:rdivide:domains', 'Domains inconsistent.')
        h = ml.compose(f, ml.ml_rdivide, g)
    elif ml.ml_bool((ml.ml_bool(ml.isa(f, 'separableApprox')) and ml.ml_bool(ml.isa(g, 'double')))):
        if ml.ml_bool(ml.ml_eq(g, 0)):
            ml.error('CHEBFUN:SEPARABLEAPPROX:rdivide:divByZero', 'Division by zero or near zero.')
        h = ml.ml_times(f, ml.ml_mrdivide(1, g))
    elif ml.ml_bool((ml.ml_bool(ml.isa(f, 'double')) and ml.ml_bool(ml.isa(g, 'separableApprox')))):
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'singleSignTest', g)
        bol = _out_0
        wzero = _out_1
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(bol, 1)) and ml.ml_bool(ml.ml_eq(wzero, 0)))):
            h = ml.compose(f, ml.ml_rdivide, g)
        else:
            ml.error('CHEBFUN:SEPARABLEAPPROX:rdivide:zero', 'Attempting to invert a SEPARABLEAPPROX with a root.')
    else:
        ml.error('CHEBFUN:CHEBFUN2:rdivide:badInputs', 'Unrecognised operation.')
    return h
