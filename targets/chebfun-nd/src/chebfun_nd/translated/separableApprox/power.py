"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/power.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def power(f: Any = _UNSET, n: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.isempty(f)):
        return f
    elif ml.ml_bool(ml.isempty(n)):
        f = n
        return f
    elif ml.ml_bool(ml.isa(f, 'double')):
        f = ml.compose(f, ml.ml_power, n)
    elif ml.ml_bool(ml.isa(n, 'double')):
        if ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_sub(ml.round(n), n)), ml.eps)):
            if ml.ml_bool(ml.isreal(f)):
                bool = ml.ml_dispatch('singleSignTest', f)
                if ml.ml_bool(ml.ml_not(bool)):
                    ml.error('CHEBFUN:SEPARABLEAPPROX:power:fractional', 'Sign change detected. Unable to represent the result.')
        f = ml.compose(f, ml.ml_power, n)
    else:
        if ml.ml_bool(ml.ml_not(ml.ml_dispatch('domainCheck', f, n))):
            ml.error('CHEBFUN:SEPARABLEAPPROX:power:domain', 'Domains must be the same')
        f = ml.compose(f, ml.ml_power, n)
    return f
