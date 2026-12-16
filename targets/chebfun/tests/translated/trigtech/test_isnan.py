"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_isnan.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isnan(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    testclass = trigtech()
    f = testclass.make((lambda x: ml.cos(ml.ml_mtimes(ml.pi, x))), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isnan(f)), 1)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.ml_power(ml.cos(ml.ml_mtimes(ml.pi, x)), 2))), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isnan(f)), 2)
    f = testclass.make(ml.NaN)
    pass_ = ml.ml_set(pass_, ml.isnan(f), 3)
    try:
        f = testclass.make((lambda x: ml.ml_add(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.NaN)))
        pass_ = ml.ml_set(pass_, ml.isnan(f), 4)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmpi(ml.ml_getfield(ME, 'message'), 'Cannot handle functions that evaluate to Inf or NaN.'), 4)
    try:
        f = testclass.make((lambda x: ml.ml_horzcat(ml.ml_add(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.NaN), ml.cos(ml.ml_mtimes(ml.pi, x)))))
        pass_ = ml.ml_set(pass_, ml.isnan(f), 5)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmpi(ml.ml_getfield(ME, 'message'), 'Cannot handle functions that evaluate to Inf or NaN.'), 5)
    return pass_
