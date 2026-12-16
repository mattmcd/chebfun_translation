"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_isequal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isequal(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        f = testclass.make((lambda x: ml.sin(x)), ml.ml_empty(), pref)
        g = f
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isequal(f, g)) and ml.ml_bool(ml.isequal(g, f))), n, 1)
        g = testclass.make((lambda x: ml.cos(x)), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(f, g)), n, 2)
        g = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(f, g)), n, 3)
        f = g
        pass_ = ml.ml_set(pass_, ml.isequal(f, g), n, 4)
        g = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.exp(x))), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(f, g)), n, 5)
    return pass_
