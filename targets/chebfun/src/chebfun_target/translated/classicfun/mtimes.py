"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@classicfun/mtimes.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mtimes(f: Any = _UNSET, c: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if c is not _UNSET:
        c = ml.ml_copy(c)
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(c)))):
        f = ml.ml_empty()
        return f
    elif ml.ml_bool(ml.ml_not(ml.isa(f, 'classicfun'))):
        if ml.ml_bool(ml.ml_gt(ml.numel(f), 1)):
            ml.error('CHEBFUN:CLASSICFUN:mtimes:size', 'Inner matrix dimensions must agree.')
        c = ml.ml_setfield(c, 'onefun', ml.ml_mtimes(ml.ml_getfield(c, 'onefun'), f))
        f = c
    elif ml.ml_bool(ml.isa(c, 'double')):
        f = ml.ml_setfield(f, 'onefun', ml.ml_mtimes(ml.ml_getfield(f, 'onefun'), c))
    elif ml.ml_bool(ml.isa(c, 'classicfun')):
        ml.error('CHEBFUN:CLASSICFUN:mtimes:classicfunMtimesClassicfun', 'Use .* to multiply CLASSICFUN objects.')
    else:
        ml.error('CHEBFUN:CLASSICFUN:mtimes:classicfunMtimesUnknown', 'mtimes does not know how to multiply a CLASSICFUN and a %s.', ml.class_(c))
    return f
