"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_scaleInvariance.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_scaleInvariance(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebtech.techPref()
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        pref = ml.ml_setfield(pref, 'happinessCheck', 'classic')
        F = (lambda x: ml.sin(ml.ml_mtimes(10000, x)))
        f = testclass.make(F, ml.ml_empty(), pref)
        scale = ml.ml_mpower(2, 300)
        f1 = testclass.make((lambda F=F, scale=scale: (lambda x: ml.ml_mtimes(ml.ml_get(F, x), scale)))(), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.ml_sub(ml.ml_getfield(f, 'coeffs'), ml.ml_mrdivide(ml.ml_getfield(f1, 'coeffs'), scale)))), n, 1)
        f2 = testclass.make((lambda F=F, scale=scale: (lambda x: ml.ml_mrdivide(ml.ml_get(F, x), scale)))(), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.ml_sub(ml.ml_getfield(f, 'coeffs'), ml.ml_mtimes(ml.ml_getfield(f2, 'coeffs'), scale)))), n, 2)
        pref = ml.ml_setfield(pref, 'happinessCheck', 'strict')
        F = (lambda x: ml.sin(ml.ml_mtimes(10000, x)))
        f = testclass.make(F, ml.ml_empty(), pref)
        scale = ml.ml_mpower(2, 300)
        f1 = testclass.make((lambda F=F, scale=scale: (lambda x: ml.ml_mtimes(ml.ml_get(F, x), scale)))(), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.ml_sub(ml.ml_getfield(f, 'coeffs'), ml.ml_mrdivide(ml.ml_getfield(f1, 'coeffs'), scale)))), n, 3)
        f2 = testclass.make((lambda F=F, scale=scale: (lambda x: ml.ml_mrdivide(ml.ml_get(F, x), scale)))(), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.ml_sub(ml.ml_getfield(f, 'coeffs'), ml.ml_mtimes(ml.ml_getfield(f2, 'coeffs'), scale)))), n, 4)
    return pass_
