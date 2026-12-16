"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/sign.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sign(f: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, pref) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    if ml.ml_bool(ml.isreal(f)):
        arbitraryPoint = 0.1273881594
        fx = ml.feval(f, ml.ml_vertcat(ml.ml_neg(1), arbitraryPoint, 1))
        meanfx = ml.mean(fx, 1)
        f = ml.ml_setfield(f, 'coeffs', ml.sign(meanfx))
    else:
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            pref = chebtech.techPref()
        pref = ml.ml_setfield(pref, 'extrapolate', 1)
        f = ml.compose(f, (lambda x: ml.ml_rdivide(x, ml.abs(x))), ml.ml_empty(), ml.ml_empty(), pref)
    return f
