"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_isinf.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isinf(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    y = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    testclass = trigtech()
    y = ml.ones(11, 1)
    y = ml.ml_set(y, ml.inf, 4)
    f = testclass.make(ml.ml_cell((ml.ml_empty(), y)), ml.ml_empty(), ml.ml_empty())
    pass_ = ml.ml_set(pass_, ml.isinf(f), 1)
    y = ml.ones(11, 1)
    y = ml.ml_set(y, ml.inf, 4)
    f = testclass.make(ml.ml_cell((ml.ml_empty(), y)), ml.ml_empty(), ml.ml_empty())
    pass_ = ml.ml_set(pass_, ml.isinf(f), 2)
    f = testclass.make((lambda x: ml.cos(ml.ml_mtimes(ml.pi, x))), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isinf(f)), 3)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x)))), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isinf(f)), 4)
    return pass_
