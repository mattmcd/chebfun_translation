"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/fracInt.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fracInt(f: Any = _UNSET, mu: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    g = ml.ml_empty()
    f = ml.ml_dispatch('simplifyExponents', f)
    exps = ml.ml_getfield(f, 'exponents')
    if ml.ml_bool(ml.ml_ne(ml.ml_get(exps, 2), 0)):
        ml.error('CHEBFUN:SINGFUN:fracInt:exponents', ml.ml_horzcat('FRACINT(F, MU) currently only supports the situation when F is ', 'smooth at the right boundary.'))
    g = f
    g = ml.ml_setfield(g, 'smoothPart', ml.ml_dispatch('fracInt', ml.ml_getfield(f, 'smoothPart'), mu, ml.ml_get(exps, 1)))
    g = ml.ml_setfield(g, 'exponents', ml.ml_add(ml.ml_getfield(f, 'exponents'), ml.ml_horzcat(mu, 0)))
    if ml.ml_bool(ml.ml_ne(ml.ml_get(exps, 1), 0)):
        g = ml.ml_dispatch('simplifyExponents', g)
    if ml.ml_bool(ml.ml_not(ml.any(ml.ml_getfield(g, 'exponents')))):
        g = ml.ml_getfield(g, 'smoothPart')
    return g
