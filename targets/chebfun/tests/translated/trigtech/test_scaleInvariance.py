"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_scaleInvariance.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_scaleInvariance(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = trigtech.techPref()
    testclass = trigtech()
    pref = ml.ml_setfield(pref, 'happinessCheck', 'classic')
    F = (lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(10, ml.pi), x)))
    f = testclass.make(F, ml.ml_empty(), pref)
    scale = ml.ml_mpower(2, 300)
    f1 = testclass.make((lambda F=F, scale=scale: (lambda x: ml.ml_mtimes(ml.ml_get(F, x), scale)))(), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.ml_sub(ml.ml_getfield(f, 'coeffs'), ml.ml_mrdivide(ml.ml_getfield(f1, 'coeffs'), scale)))), 1)
    f2 = testclass.make((lambda F=F, scale=scale: (lambda x: ml.ml_mrdivide(ml.ml_get(F, x), scale)))(), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.ml_sub(ml.ml_getfield(f, 'coeffs'), ml.ml_mtimes(ml.ml_getfield(f2, 'coeffs'), scale)))), 2)
    return pass_
