"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_sign.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_sign(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    testclass = trigtech()
    F = (lambda x: ml.ml_add(ml.sin(ml.ml_mtimes(ml.pi, x)), 2))
    f = testclass.make((lambda F=F: (lambda x: ml.ml_get(F, x)))(), ml.ml_empty(), pref)
    h = ml.sign(f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(h, 1)), ml.ml_mtimes(10, ml.eps)), 1)
    f2 = testclass.make((lambda F=F: (lambda x: ml.ml_neg(ml.ml_get(F, x))))(), ml.ml_empty(), pref)
    h = ml.sign(f2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_add(h, 1)), ml.ml_mtimes(10, ml.eps)), 2)
    F = (lambda x: ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x)))
    f = testclass.make((lambda F=F: (lambda x: ml.ml_get(F, x)))(), ml.ml_empty(), pref)
    h = ml.sign(f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(h, f)), ml.ml_mtimes(10, ml.eps)), 3)
    xx = ml.linspace(ml.ml_neg(0.95), 0.97)
    F = (lambda x: ml.ml_horzcat(ml.ml_times(ml.ml_add(2, ml.sin(ml.ml_mtimes(ml.pi, x))), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x))), ml.ml_times(ml.ml_neg(ml.ml_add(2, ml.sin(ml.ml_mtimes(ml.pi, x)))), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x))), ml.ml_add(2, ml.sin(ml.ml_mtimes(ml.pi, x)))))
    f = testclass.make((lambda F=F: (lambda x: ml.ml_get(F, x)))(), ml.ml_empty(), pref)
    ff = ml.feval(f, xx)
    gg = ml.ml_rdivide(ff, ml.abs(ff))
    h = ml.sign(f)
    hh = ml.feval(h, xx)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(hh, gg), ml.inf), ml.ml_mtimes(10, ml.eps)), 4)
    return pass_
