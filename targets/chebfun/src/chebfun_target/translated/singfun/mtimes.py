"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/mtimes.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mtimes(f: Any = _UNSET, c: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(c)))):
        f = ml.ml_empty()
    elif ml.ml_bool(ml.ml_not(ml.isa(f, 'singfun'))):
        f = ml.ml_mtimes(c, f)
    elif ml.ml_bool(ml.isa(c, 'double')):
        if ml.ml_bool(ml.ml_gt(ml.numel(c), 1)):
            ml.error('CHEBFUN:SINGFUN:mtimes:size', 'Inner matrix dimensions must agree.')
        f = ml.ml_setfield(f, 'smoothPart', ml.ml_mtimes(ml.ml_getfield(f, 'smoothPart'), c))
    elif ml.ml_bool(ml.isa(c, 'singfun')):
        ml.error('CHEBFUN:SINGFUN:mtimes:singfunMtimesSingfun', 'Use .* to multiply SINGFUN objects.')
    else:
        ml.error('CHEBFUN:SINGFUN:mtimes:singfunMtimesUnknown', 'mtimes does not know how to multiply a SINGFUN and a %s.', ml.class_(c))
    return f
