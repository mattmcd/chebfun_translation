"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_deriv.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_deriv(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    u = chebfun((lambda x: ml.sin(ml.exp(x))), ml.ml_horzcat(0, 2))
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_dispatch('deriv', u, 1), ml.feval(ml.diff(u), 1))), 0), 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_dispatch('deriv', u, 0.5, 3), ml.feval(ml.diff(u, 3), 0.5))), 0), 2)
    xx = ml.linspace(0.1, 0.5, 11)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_dispatch('deriv', u, xx), ml.feval(ml.diff(u), xx))), 0), 3)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_dispatch('deriv', u, xx, 4), ml.feval(ml.diff(u, 4), xx))), 0), 4)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_dispatch('deriv', ml.ml_horzcat(u, ml.cos(u)), xx), ml.feval(ml.diff(ml.ml_horzcat(u, ml.cos(u))), xx))), 0), 5)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_dispatch('deriv', ml.ml_horzcat(u, ml.cos(u)), xx, 2), ml.feval(ml.diff(ml.ml_horzcat(u, ml.cos(u)), 2), xx))), 0), 6)
    x = chebfun((lambda x: x), ml.ml_horzcat(ml.ml_neg(1), 1))
    v = ml.cumsum(ml.sign(x))
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.feval(ml.diff(v), 0, 'left'), ml.ml_dispatch('deriv', v, 0, 'left'))), 0), 7)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.feval(ml.diff(v, 2), 0, '+'), ml.ml_dispatch('deriv', v, 0, '+', 2))), 0), 8)
    return pass_
