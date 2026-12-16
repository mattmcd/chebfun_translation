"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_isreal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isreal(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    testclass = trigtech()
    f = testclass.make((lambda x: ml.ml_add(ml.sin(ml.ml_mtimes(ml.ml_mtimes(100, ml.pi), x)), ml.ml_mtimes(1j, ml.sin(ml.cos(ml.ml_mtimes(ml.ml_mtimes(10, ml.pi), x)))))), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isreal(f)), 1)
    f = testclass.make((lambda x: ml.ml_mtimes(1j, ml.cos(ml.ml_mtimes(ml.pi, x)))), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isreal(f)), 2)
    f = testclass.make((lambda x: ml.sin(ml.ml_mtimes(ml.pi, x))), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.isreal(f), 3)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.ml_add(ml.sin(ml.ml_mtimes(ml.ml_mtimes(100, ml.pi), x)), ml.ml_mtimes(1j, ml.sin(ml.cos(ml.ml_mtimes(ml.ml_mtimes(10, ml.pi), x))))), ml.cos(ml.ml_mtimes(ml.ml_mtimes(10, ml.pi), x)))), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isreal(f)), 4)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.ml_mtimes(1j, ml.cos(ml.ml_mtimes(ml.pi, x))), ml.cos(ml.sin(ml.ml_mtimes(ml.pi, x))))), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isreal(f)), 5)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.ml_mtimes(20, ml.pi), x)), ml.cos(ml.sin(ml.ml_mtimes(ml.pi, x))))), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.isreal(f), 6)
    return pass_
