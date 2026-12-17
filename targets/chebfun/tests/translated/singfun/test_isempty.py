"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/singfun/test_isempty.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isempty(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    f = singfun()
    g = singfun.zeroSingFun()
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(ml.ml_neg(1), 0))
    h = singfun((lambda x: ml.ml_rdivide(1, ml.ml_add(1, x))), data)
    pass_ = ml.ml_set(pass_, ml.isempty(f), 1)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(g)), 2)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(h)), 3)
    return pass_
