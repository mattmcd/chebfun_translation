"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_iszero.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_iszero(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    f = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    testclass = trigtech()
    f = testclass.make(0, pref)
    f = ml.ml_setfield(f, 'values', ml.ml_vertcat(ml.ml_horzcat(0, 1, 0), ml.ml_horzcat(0, 0, ml.NaN)))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_dispatch('iszero', f), ml.ml_horzcat(1, 0, 0))), 1)
    f = ml.ml_setfield(f, 'values', ml.ml_horzcat(0, ml.NaN, 1))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_dispatch('iszero', f), ml.ml_horzcat(1, 0, 0))), 2)
    f = ml.ml_setfield(f, 'values', ml.ml_ctranspose(ml.ml_horzcat(0, ml.NaN, 1)))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_dispatch('iszero', f), 0)), 3)
    f = ml.ml_setfield(f, 'values', ml.zeros(3, 1))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_dispatch('iszero', f), 1)), 4)
    f = ml.ml_setfield(f, 'values', ml.NaN)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_dispatch('iszero', f), 0)), 5)
    return pass_
