"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_abs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_abs(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = trigtech.techPref()
    testclass = trigtech()
    F = (lambda x: ml.ml_add(ml.sin(ml.ml_mtimes(ml.pi, x)), 2))
    f = testclass.make((lambda F=F: (lambda x: ml.ml_get(F, x)))(), ml.ml_empty(), pref)
    h = ml.abs(f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(h, f)), ml.ml_mtimes(10, ml.eps)), 1)
    f2 = testclass.make((lambda F=F: (lambda x: ml.ml_neg(ml.ml_get(F, x))))(), ml.ml_empty(), pref)
    h = ml.abs(f2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_add(h, f2)), ml.ml_mtimes(10, ml.eps)), 2)
    F = (lambda x: ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x)))
    f = testclass.make((lambda F=F: (lambda x: ml.ml_get(F, x)))(), ml.ml_empty(), pref)
    h = ml.abs(f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(h, 1)), ml.ml_mtimes(10, ml.eps)), 3)
    F = (lambda x: ml.ml_horzcat(ml.ml_times(ml.ml_add(2, ml.sin(ml.ml_mtimes(ml.pi, x))), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x))), ml.ml_times(ml.ml_neg(ml.ml_add(2, ml.sin(ml.ml_mtimes(ml.pi, x)))), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x))), ml.ml_add(2, ml.sin(ml.ml_mtimes(ml.pi, x)))))
    f = testclass.make((lambda F=F: (lambda x: ml.ml_get(F, x)))(), ml.ml_empty(), pref)
    g = testclass.make((lambda x: ml.ml_horzcat(ml.ml_add(2, ml.sin(ml.ml_mtimes(ml.pi, x))), ml.ml_add(2, ml.sin(ml.ml_mtimes(ml.pi, x))), ml.ml_add(2, ml.sin(ml.ml_mtimes(ml.pi, x))))))
    h = ml.abs(f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(h, g)), ml.ml_mtimes(10, ml.eps)), 4)
    return pass_
