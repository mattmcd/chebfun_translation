"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_isreal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isreal(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        f = testclass.make((lambda x: ml.ml_add(ml.sin(x), ml.ml_mtimes(1j, ml.cos(x)))), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, ml.ml_not(ml.isreal(f)), n, 1)
        f = testclass.make((lambda x: ml.ml_mtimes(1j, ml.cos(x))), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, ml.ml_not(ml.isreal(f)), n, 2)
        f = testclass.make((lambda x: ml.sin(x)), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, ml.isreal(f), n, 3)
        f = testclass.make((lambda x: ml.ml_horzcat(ml.ml_add(ml.sin(x), ml.ml_mtimes(1j, ml.cos(x))), ml.exp(x))), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, ml.ml_not(ml.isreal(f)), n, 4)
        f = testclass.make((lambda x: ml.ml_horzcat(ml.ml_mtimes(1j, ml.cos(x)), ml.exp(x))), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, ml.ml_not(ml.isreal(f)), n, 5)
        f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.exp(x))), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, ml.isreal(f), n, 6)
    return pass_
