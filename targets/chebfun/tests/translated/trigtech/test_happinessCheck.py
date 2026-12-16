"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_happinessCheck.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_happinessCheck(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    testclass = trigtech()
    tol = ml.ml_mtimes(50, ml.ml_getfield(pref, 'chebfuneps'))
    x = testclass.trigpts(33)
    omega = 8
    f = (lambda omega=omega: (lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(omega, ml.pi), x))))()
    g = testclass.make(ml.ml_get(f, x))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'happinessCheck', g, f, ml.ml_empty(), ml.ml_empty(), pref)
    ishappy = _out_0
    tail = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_eq(tail, ml.ml_add(ml.ml_mtimes(2, omega), 1)), 1)
    pass_ = ml.ml_set(pass_, ishappy, 2)
    omega = 7
    f = (lambda omega=omega: (lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(ml.floor(ml.ml_mrdivide(omega, 2)), ml.pi), x)), ml.ml_add(ml.sin(ml.ml_mtimes(ml.ml_mtimes(omega, ml.pi), x)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(omega, ml.pi), x))))))()
    g = testclass.make(ml.ml_get(f, x))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'happinessCheck', g, f, ml.ml_empty(), ml.ml_empty(), pref)
    ishappy = _out_0
    tail = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_eq(tail, ml.ml_add(ml.ml_mtimes(2, omega), 1)), 3)
    pass_ = ml.ml_set(pass_, ishappy, 4)
    k = ml.ml_mtimes(4, 8)
    m = ml.ml_mrdivide(k, 4)
    x = testclass.trigpts(ml.ml_add(k, 1))
    f = (lambda k=k, m=m: (lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(ml.ml_add(ml.ml_add(k, m), 1), ml.pi), x))))()
    pref = ml.ml_setfield(pref, 'sampleTest', 0)
    g = testclass.make(ml.ml_get(f, x))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'happinessCheck', g, f, ml.ml_empty(), ml.ml_empty(), pref)
    ishappy = _out_0
    tail = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ishappy) and ml.ml_bool(ml.ml_eq(tail, ml.ml_add(ml.ml_mtimes(2, m), 1)))), 5)
    pref = ml.ml_setfield(pref, 'sampleTest', 1)
    g = testclass.make(ml.ml_get(f, x))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'happinessCheck', g, f, ml.ml_empty(), ml.ml_empty(), pref)
    ishappy = _out_0
    tail = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_not(ishappy)) and ml.ml_bool(ml.ml_eq(tail, 33))), 6)
    return pass_
