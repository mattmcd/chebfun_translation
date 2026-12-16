"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_any.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_any(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    testclass = trigtech()
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(testclass)), 1)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.ml_mtimes(0, x), ml.cos(ml.ml_mtimes(ml.pi, x)))))
    pass_ = ml.ml_set(pass_, ml.isequal(ml.any(f), ml.ml_horzcat(1, 0, 1)), 2)
    g = ml.any(f, 2)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.ml_getfield(g, 'coeffs'), 1), 3)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.ml_mtimes(0, x), ml.ml_mtimes(0, x))))
    g = ml.any(f, 2)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.ml_getfield(g, 'coeffs'), 0), 4)
    return pass_
