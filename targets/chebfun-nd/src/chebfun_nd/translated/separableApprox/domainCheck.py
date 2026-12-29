"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/domainCheck.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def domainCheck(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) and ml.ml_bool(ml.isempty(g)))):
        out = ml.true
        return out
    elif ml.ml_bool(ml.xor(ml.isempty(f), ml.isempty(g))):
        out = ml.false
        return out
    fcols = ml.ml_getfield(f, 'cols')
    frows = ml.ml_getfield(f, 'rows')
    gcols = ml.ml_getfield(g, 'cols')
    grows = ml.ml_getfield(g, 'rows')
    out = ml.ml_and(ml.ml_dispatch('domainCheck', fcols, gcols), ml.ml_dispatch('domainCheck', frows, grows))
    return out
