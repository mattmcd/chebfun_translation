"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_isempty.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isempty(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    pass_ = ml.ml_empty()
    testclass = trigtech()
    f = testclass.make()
    pass_ = ml.ml_set(pass_, ml.isempty(f), 1)
    f = testclass.make((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(200, ml.pi), x))))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(f)), 2)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.ml_mtimes(200, ml.pi), x)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(200, ml.pi), x)))))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(f)), 3)
    f = ml.ml_horzcat(testclass.make((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(200, ml.pi), x)))), testclass.make((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(200, ml.pi), x)))))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(f)), 4)
    f = ml.ml_horzcat(testclass.make(), testclass.make())
    pass_ = ml.ml_set(pass_, ml.isempty(f), 5)
    return pass_
