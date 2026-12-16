"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_isequal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isequal(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    testclass = trigtech()
    f = testclass.make((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(200, ml.pi), x))), ml.ml_empty(), pref)
    g = f
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isequal(f, g)) and ml.ml_bool(ml.isequal(g, f))), 1)
    g = testclass.make((lambda x: ml.cos(ml.ml_mtimes(ml.ml_mtimes(200, ml.pi), x))), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(f, g)), 2)
    g = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.ml_mtimes(200, ml.pi), x)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(200, ml.pi), x)))), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(f, g)), 3)
    f = g
    pass_ = ml.ml_set(pass_, ml.isequal(f, g), 4)
    g = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.ml_mtimes(200, ml.pi), x)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(1j, 200), ml.pi), x)))), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(f, g)), 5)
    return pass_
