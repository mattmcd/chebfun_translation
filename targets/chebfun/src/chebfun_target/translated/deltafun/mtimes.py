"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/mtimes.m via matlab-backends (NumPy)."""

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
        return f
    elif ml.ml_bool(ml.ml_not(ml.isa(f, 'deltafun'))):
        f = ml.ml_mtimes(c, f)
    elif ml.ml_bool(ml.isa(c, 'double')):
        if ml.ml_bool(ml.ml_not(ml.isscalar(c))):
            ml.error('CHEBFUN:DELTAFUN:mtimes:size', 'Inner matrix dimensions must agree.')
        f = ml.ml_setfield(f, 'funPart', ml.ml_mtimes(ml.ml_getfield(f, 'funPart'), c))
        f = ml.ml_setfield(f, 'deltaMag', ml.ml_mtimes(ml.ml_getfield(f, 'deltaMag'), c))
    elif ml.ml_bool(ml.isa(c, 'deltafun')):
        ml.error('CHEBFUN:DELTAFUN:mtimes:deltafunMtimesdeltafun', 'Use .* to multiply DELTAFUN objects.')
    else:
        ml.error('CHEBFUN:DELTAFUN:mtimes:deltafunMtimesUnknown', 'mtimes does not know how to multiply a DELTAFUN and a %s.', ml.class_(c))
    return f
