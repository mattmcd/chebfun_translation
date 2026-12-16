"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_sign.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_sign(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebtech.techPref()
    for type in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(type, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        F = (lambda x: ml.ml_add(ml.sin(x), 2))
        f = testclass.make((lambda F=F: (lambda x: ml.ml_get(F, x)))(), ml.ml_empty(), pref)
        h = ml.sign(f)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(h, 1)), ml.ml_mtimes(10, ml.eps)), type, 1)
        f2 = testclass.make((lambda F=F: (lambda x: ml.ml_neg(ml.ml_get(F, x))))(), ml.ml_empty(), pref)
        h = ml.sign(f2)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_add(h, 1)), ml.ml_mtimes(10, ml.eps)), type, 2)
        F = (lambda x: ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x)))
        f = testclass.make((lambda F=F: (lambda x: ml.ml_get(F, x)))(), ml.ml_empty(), pref)
        h = ml.sign(f)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(h, f)), ml.ml_mtimes(1e2, ml.eps)), type, 3)
        xx = ml.linspace(ml.ml_neg(0.95), 0.97)
        F = (lambda x: ml.ml_horzcat(ml.ml_times(ml.ml_add(2, ml.sin(x)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x))), ml.ml_times(ml.ml_neg(ml.ml_add(2, ml.sin(x))), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x))), ml.ml_add(2, ml.sin(x))))
        f = testclass.make((lambda F=F: (lambda x: ml.ml_get(F, x)))(), ml.ml_empty(), pref)
        ff = ml.feval(f, xx)
        gg = ml.ml_rdivide(ff, ml.abs(ff))
        h = ml.sign(f)
        hh = ml.feval(h, xx)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(hh, gg), ml.inf), ml.ml_mtimes(10, ml.eps)), type, 4)
    return pass_
