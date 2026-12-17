"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/adchebfun/test_lintest_rdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
adchebfun = LazySymbol('chebfun_target.translated.adchebfun._class', 'adchebfun')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_lintest_rdivide() -> Any:
    pass_ = ml.ml_empty()
    x = chebfun((lambda x: x))
    u = ml.ml_add(adchebfun(x), 2)
    v = ml.ml_add(adchebfun(x), 3)
    pass_ = ml.ml_empty()
    w = ml.ml_mrdivide(u, 2)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_getfield(w, 'linearity'), 1), ml.ml_add(ml.length(pass_), 1))
    w = ml.ml_rdivide(u, ml.ml_add(x, 2))
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_getfield(w, 'linearity'), 1), ml.ml_add(ml.length(pass_), 1))
    w = ml.ml_rdivide(ml.sin(u), ml.ml_add(x, 2))
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_getfield(w, 'linearity'), 0), ml.ml_add(ml.length(pass_), 1))
    w = ml.ml_rdivide(2, u)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_getfield(w, 'linearity'), 0), ml.ml_add(ml.length(pass_), 1))
    w = ml.ml_rdivide(x, u)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_getfield(w, 'linearity'), 0), ml.ml_add(ml.length(pass_), 1))
    w = ml.ml_rdivide(u, ml.ml_add(u, 2))
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_getfield(w, 'linearity'), 0), ml.ml_add(ml.length(pass_), 1))
    u = ml.ml_dispatch('seed', u, 1, 2)
    v = ml.ml_dispatch('seed', v, 2, 2)
    w = ml.ml_mrdivide(u, 2)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(w, 'linearity'), ml.ml_horzcat(1, 1))), ml.ml_add(ml.length(pass_), 1))
    w = ml.ml_rdivide(u, ml.ml_add(x, 2))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(w, 'linearity'), ml.ml_horzcat(1, 1))), ml.ml_add(ml.length(pass_), 1))
    w = ml.ml_mrdivide(ml.sin(u), 2)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(w, 'linearity'), ml.ml_horzcat(0, 1))), ml.ml_add(ml.length(pass_), 1))
    w = ml.ml_rdivide(2, u)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(w, 'linearity'), ml.ml_horzcat(0, 1))), ml.ml_add(ml.length(pass_), 1))
    w = ml.ml_rdivide(x, u)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(w, 'linearity'), ml.ml_horzcat(0, 1))), ml.ml_add(ml.length(pass_), 1))
    w = ml.ml_rdivide(u, ml.ml_add(u, 2))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(w, 'linearity'), ml.ml_horzcat(0, 1))), ml.ml_add(ml.length(pass_), 1))
    w = ml.ml_rdivide(u, v)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(w, 'linearity'), ml.ml_horzcat(0, 0))), ml.ml_add(ml.length(pass_), 1))
    w = ml.ml_rdivide(ml.sin(u), v)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(w, 'linearity'), ml.ml_horzcat(0, 0))), ml.ml_add(ml.length(pass_), 1))
    w = ml.ml_rdivide(u, ml.ml_times(u, v))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(w, 'linearity'), ml.ml_horzcat(0, 0))), ml.ml_add(ml.length(pass_), 1))
    return pass_
