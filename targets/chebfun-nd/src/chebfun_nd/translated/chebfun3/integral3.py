"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/integral3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def integral3(f: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dom) if _a is not _UNSET])
    I = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        I = ml.ml_empty()
        return I
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        I = ml.ml_dispatch('sum3', f)
    elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
        if ml.ml_bool((ml.ml_bool(ml.isa(dom, 'double')) and ml.ml_bool(ml.ml_eq(ml.numel(dom), 6)))):
            g = ml.ml_dispatch('restrict', f, dom)
            I = ml.ml_dispatch('sum3', g)
        else:
            ml.error('CHEBFUN:CHEBFUN3:integral3:baddomain', 'Domain should have six corners.')
    else:
        ml.error('CHEBFUN:CHEBFUN3:integral3:nargin', 'Too many input arguments.')
    return I
