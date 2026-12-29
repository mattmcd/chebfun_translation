"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3t/domainCheck.m via matlab-backends (NumPy)."""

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
    hscaleF = ml.norm(ml.ml_getfield(f, 'domain'), ml.inf)
    hscaleG = ml.norm(ml.ml_getfield(g, 'domain'), ml.inf)
    hscale = ml.max(hscaleF, hscaleG)
    err = ml.ml_sub(ml.ml_getfield(f, 'domain'), ml.ml_getfield(g, 'domain'))
    out = ml.all(ml.ml_lt(ml.abs(err), ml.ml_mtimes(1e-15, hscale)))
    return out
