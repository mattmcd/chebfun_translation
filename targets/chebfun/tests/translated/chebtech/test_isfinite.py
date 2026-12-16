"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_isfinite.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isfinite(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    y = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    p = pref
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        y = ml.ones(11, 1)
        y = ml.ml_set(y, ml.inf, 4)
        f = testclass.make(ml.ml_cell((ml.ml_empty(), y)), ml.ml_empty(), ml.ml_empty())
        pass_ = ml.ml_set(pass_, ml.ml_not(ml.isfinite(f)), n, 1)
        y = ml.ones(11, 1)
        y = ml.ml_set(y, ml.inf, 4)
        f = testclass.make(ml.ml_cell((ml.ml_empty(), y)), ml.ml_empty(), p)
        pass_ = ml.ml_set(pass_, ml.ml_not(ml.isfinite(f)), n, 2)
        p = pref
        f = testclass.make((lambda x: x), ml.ml_empty(), p)
        pass_ = ml.ml_set(pass_, ml.isfinite(f), n, 3)
        f = testclass.make((lambda x: ml.ml_horzcat(x, x)), ml.ml_empty(), p)
        pass_ = ml.ml_set(pass_, ml.isfinite(f), n, 4)
    return pass_
