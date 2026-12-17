"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/adchebfun/test_linearityDetection.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
adchebfun = LazySymbol('chebfun_target.translated.adchebfun._class', 'adchebfun')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_linearityDetection() -> Any:
    pass_ = ml.ml_empty()
    seedRNG(6179)
    N = 8
    u1 = chebfun(ml.ml_add(ml.ml_mtimes(0.1, ml.rand(N, 1)), 0.5))
    u2 = chebfun(ml.ml_add(ml.ml_mtimes(0.1, ml.rand(N, 1)), 0.5))
    v1 = ml.ml_dispatch('seed', adchebfun(u1), 1, 2)
    v2 = ml.ml_dispatch('seed', adchebfun(u2), 2, 2)
    w1 = chebfun(ml.ml_add(ml.ml_mtimes(0.1, ml.rand(N, 1)), 0.5))
    w2 = chebfun(ml.ml_add(ml.ml_mtimes(0.1, ml.rand(N, 1)), 0.5))
    s1 = ml.rand()
    s2 = ml.rand()
    pass_ = ml.ml_empty()
    f = ml.ml_add(ml.sin(v1), w1)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(f, 'linearity'), ml.ml_horzcat(0, 1))), ml.ml_add(ml.length(pass_), 1))
    f = ml.ml_add(ml.sin(v1), v1)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(f, 'linearity'), ml.ml_horzcat(0, 1))), ml.ml_add(ml.length(pass_), 1))
    f = ml.ml_add(ml.cos(v1), ml.exp(w2))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(f, 'linearity'), ml.ml_horzcat(0, 1))), ml.ml_add(ml.length(pass_), 1))
    f = ml.ml_add(ml.log(ml.ml_add(v2, 2)), ml.exp(s1))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(f, 'linearity'), ml.ml_horzcat(1, 0))), ml.ml_add(ml.length(pass_), 1))
    f = ml.ml_sub(ml.sin(v1), ml.exp(v2))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(f, 'linearity'), ml.ml_horzcat(0, 0))), ml.ml_add(ml.length(pass_), 1))
    f = ml.ml_sub(ml.sin(v1), ml.diff(v2))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(f, 'linearity'), ml.ml_horzcat(0, 1))), ml.ml_add(ml.length(pass_), 1))
    f = ml.ml_sub(ml.sin(v1), ml.diff(v2))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(f, 'linearity'), ml.ml_horzcat(0, 1))), ml.ml_add(ml.length(pass_), 1))
    f = ml.ml_times(ml.tan(v2), w2)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(f, 'linearity'), ml.ml_horzcat(1, 0))), ml.ml_add(ml.length(pass_), 1))
    f = ml.ml_mrdivide(ml.ml_times(w2, ml.log2(ml.ml_add(v1, 2))), 4)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(f, 'linearity'), ml.ml_horzcat(0, 1))), ml.ml_add(ml.length(pass_), 1))
    u3 = chebfun(ml.ml_add(ml.ml_mtimes(0.1, ml.rand(N, 1)), 0.5))
    v1 = ml.ml_dispatch('seed', adchebfun(u1), 1, 3)
    v2 = ml.ml_dispatch('seed', adchebfun(u2), 2, 3)
    v3 = ml.ml_dispatch('seed', adchebfun(u3), 3, 3)
    f = ml.ml_add(ml.ml_times(v1, v3), v2)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(f, 'linearity'), ml.ml_horzcat(0, 1, 0))), ml.ml_add(ml.length(pass_), 1))
    f = ml.ml_add(ml.ml_rdivide(v1, ml.ml_add(v3, 2)), v2)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(f, 'linearity'), ml.ml_horzcat(0, 1, 0))), ml.ml_add(ml.length(pass_), 1))
    f = ml.ml_add(ml.ml_add(v1, ml.ml_power(v2, 2)), ml.csc(v3))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(f, 'linearity'), ml.ml_horzcat(1, 0, 0))), ml.ml_add(ml.length(pass_), 1))
    return pass_
