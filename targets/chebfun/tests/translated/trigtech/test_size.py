"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_size.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_size(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    p = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    testclass = trigtech()
    f = testclass.make((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(10, ml.pi), x))), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(f), ml.size(ml.ml_getfield(f, 'coeffs')))), 1)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.ml_mtimes(19, ml.pi), x)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(22, ml.pi), x)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(10j, ml.pi), x)))), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(f), ml.size(ml.ml_getfield(f, 'coeffs')))), 2)
    p = pref
    p = ml.ml_setfield(p, 'fixedLength', 101)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.ml_mtimes(19, ml.pi), x)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(22, ml.pi), x)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(10j, ml.pi), x)))), ml.ml_empty(), p)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(f), ml.ml_horzcat(101, 3))), 3)
    return pass_
