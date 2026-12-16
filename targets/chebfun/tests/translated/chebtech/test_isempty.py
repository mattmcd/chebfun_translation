"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_isempty.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isempty(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    pass_ = ml.ml_empty()
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        f = testclass.make()
        pass_ = ml.ml_set(pass_, ml.isempty(f), n, 1)
        f = testclass.make(ml.sin)
        pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(f)), n, 2)
        f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))))
        pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(f)), n, 3)
        f = ml.ml_horzcat(testclass.make(ml.sin), testclass.make(ml.sin))
        pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(f)), n, 4)
        f = ml.ml_horzcat(testclass.make(), testclass.make())
        pass_ = ml.ml_set(pass_, ml.isempty(f), n, 5)
    return pass_
