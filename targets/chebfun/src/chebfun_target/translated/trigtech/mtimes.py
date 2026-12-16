"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/mtimes.m via matlab-backends (NumPy)."""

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
    elif ml.ml_bool(ml.ml_not(ml.isa(f, 'trigtech'))):
        if ml.ml_bool(ml.ml_gt(ml.numel(f), 1)):
            ml.error('CHEBFUN:TRIGTECH:mtimes:size', 'Inner matrix dimensions must agree.')
        f = ml.ml_mtimes(c, f)
        return f
    elif ml.ml_bool(ml.isa(c, 'double')):
        if ml.ml_bool((ml.ml_bool(ml.ml_ne(ml.size(ml.ml_getfield(f, 'values'), 2), ml.size(c, 1))) and ml.ml_bool(ml.ml_gt(ml.numel(c), 1)))):
            ml.error('CHEBFUN:TRIGTECH:mtimes:size2', 'Inner matrix dimensions must agree.')
        f = ml.ml_setfield(f, 'values', ml.ml_mtimes(ml.ml_getfield(f, 'values'), c))
        f = ml.ml_setfield(f, 'coeffs', ml.ml_mtimes(ml.ml_getfield(f, 'coeffs'), c))
        f = ml.ml_setfield(f, 'isReal', ml.repmat(ml.ml_and(ml.all(ml.ml_getfield(f, 'isReal')), ml.isreal(c)), 1, ml.size(c, 2)))
        if ml.ml_bool(ml.all(ml.ml_eq(ml.ml_dispatch('vscale', f), 0))):
            f = ml.ml_setfield(f, 'values', ml.zeros(1, ml.size(ml.ml_getfield(f, 'values'), 2)))
            f = ml.ml_setfield(f, 'coeffs', ml.zeros(1, ml.size(ml.ml_getfield(f, 'values'), 2)))
    elif ml.ml_bool(ml.isa(c, 'trigtech')):
        ml.error('CHEBFUN:TRIGTECH:mtimes:trigtechMtimesTrigtech', 'Use .* to multiply TRIGTECH objects.')
    else:
        ml.error('CHEBFUN:TRIGTECH:mtimes:trigtechMtimesUnknown', 'mtimes does not know how to multiply a TRIGTECH and a %s.', ml.class_(c))
    return f
