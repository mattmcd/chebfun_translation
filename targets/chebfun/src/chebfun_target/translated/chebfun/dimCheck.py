"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/dimCheck.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def dimCheck(f: Any = _UNSET, g: Any = _UNSET, _unused_0: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, g, _unused_0) if _a is not _UNSET])
    out = ml.ml_empty()
    nf = ml.ml_dispatch('numColumns', f)
    ng = ml.ml_dispatch('numColumns', g)
    if ml.ml_bool(ml.ml_eq(nf, ng)):
        out = 1
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(nf, 1)) or ml.ml_bool(ml.ml_eq(ng, 1)))):
        out = ml.ml_neg(1)
    else:
        out = 0
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(out, ml.ml_neg(1))) and ml.ml_bool(ml.verLessThan('matlab', '9.1')))):
        out = 0
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(out, 0)) and ml.ml_bool(ml.ml_eq(_nargin, 2)))):
        ME = ml.MException('CHEBFUN:CHEBFUN:dimCheck:dim', 'Matrix dimensions must agree.')
        ml.throwAsCaller(ME)
    return out
