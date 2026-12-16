"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/polyfit.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
cheb2leg = LazySymbol('chebfun_target.translated.cheb2leg', 'cheb2leg')
leg2cheb = LazySymbol('chebfun_target.translated.leg2cheb', 'leg2cheb')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def polyfit(f: Any = _UNSET, n: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.ml_gt(ml.size(f, 2), 1)):
        ml.error('CHEBFUN:CHEBTECH:polyfit:polyfit', 'Array-valued CHEBTECH objects are not supported by POLYFIT().')
    if ml.ml_bool(ml.ml_le(n, ml.length(f))):
        c_cheb = ml.ml_getfield(f, 'coeffs')
        c_leg = cheb2leg(c_cheb)
        c_leg = ml.ml_get(c_leg, ml.ml_colon(ml.ml_add(ml.ml_sub(ml.ml_end(c_leg, 0, 1), n), 1), ml.ml_end(c_leg, 0, 1)))
        c_cheb = leg2cheb(c_leg)
        f = ml.ml_setfield(f, 'coeffs', c_cheb)
    return f
