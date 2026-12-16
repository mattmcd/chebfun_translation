"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/mtimes.m via matlab-backends (NumPy)."""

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
    elif ml.ml_bool(ml.ml_not(ml.isa(f, 'chebtech'))):
        if ml.ml_bool(ml.ml_gt(ml.numel(f), 1)):
            ml.error('CHEBFUN:CHEBTECH:mtimes:size', 'Inner matrix dimensions must agree.')
        f = ml.ml_mtimes(c, f)
        return f
    elif ml.ml_bool(ml.isa(c, 'double')):
        if ml.ml_bool((ml.ml_bool(ml.ml_ne(ml.size(ml.ml_getfield(f, 'coeffs'), 2), ml.size(c, 1))) and ml.ml_bool(ml.ml_gt(ml.numel(c), 1)))):
            ml.error('CHEBFUN:CHEBTECH:mtimes:size2', 'Inner matrix dimensions must agree.')
        f = ml.ml_setfield(f, 'coeffs', ml.ml_mtimes(ml.ml_getfield(f, 'coeffs'), c))
        if ml.ml_bool(ml.all(ml.ml_eq(ml.ml_dispatch('vscale', f), 0))):
            f = ml.ml_setfield(f, 'coeffs', ml.zeros(1, ml.size(ml.ml_getfield(f, 'coeffs'), 2)))
    elif ml.ml_bool(ml.isa(c, 'chebtech')):
        ml.error('CHEBFUN:CHEBTECH:mtimes:chebtechMtimesChebtech', 'Use .* to multiply CHEBTECH objects.')
    else:
        ml.error('CHEBFUN:CHEBTECH:mtimes:chebtechMtimesUnknown', 'mtimes does not know how to multiply a CHEBTECH and a %s.', ml.class_(c))
    return f
