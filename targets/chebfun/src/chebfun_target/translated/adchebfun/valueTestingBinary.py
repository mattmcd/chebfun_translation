"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@adchebfun/valueTestingBinary.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
adchebfun = LazySymbol('chebfun_target.translated.adchebfun._class', 'adchebfun')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def valueTestingBinary(func: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        err = ml.ml_empty()
        lin = ml.ml_empty()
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
        err = ml.zeros(1, 5)
        lin = err
        v1v2 = ml.ml_get(func, v1, v2)
        v1w2 = ml.ml_get(func, v1, w2)
        w1v2 = ml.ml_get(func, w1, v2)
        v1s2 = ml.ml_get(func, v1, s2)
        s1v2 = ml.ml_get(func, s1, v2)
        u1u2 = ml.ml_get(func, u1, u2)
        u1w2 = ml.ml_get(func, u1, w2)
        w1u2 = ml.ml_get(func, w1, u2)
        u1s2 = ml.ml_get(func, u1, s2)
        s1u2 = ml.ml_get(func, s1, u2)
        err = ml.ml_set_cow(err, ml.norm(ml.ml_sub(ml.ml_getfield(v1v2, 'func'), u1u2)), 1)
        err = ml.ml_set_cow(err, ml.norm(ml.ml_sub(ml.ml_getfield(v1w2, 'func'), u1w2)), 2)
        err = ml.ml_set_cow(err, ml.norm(ml.ml_sub(ml.ml_getfield(w1v2, 'func'), w1u2)), 3)
        err = ml.ml_set_cow(err, ml.norm(ml.ml_sub(ml.ml_getfield(v1s2, 'func'), u1s2)), 4)
        err = ml.ml_set_cow(err, ml.norm(ml.ml_sub(ml.ml_getfield(s1v2, 'func'), s1u2)), 5)
        lin = ml.ml_set_cow(lin, ml.ml_dispatch('isLinear', v1v2), 1)
        lin = ml.ml_set_cow(lin, ml.ml_dispatch('isLinear', v1w2), 2)
        lin = ml.ml_set_cow(lin, ml.ml_dispatch('isLinear', w1v2), 3)
        lin = ml.ml_set_cow(lin, ml.ml_dispatch('isLinear', v1s2), 4)
        lin = ml.ml_set_cow(lin, ml.ml_dispatch('isLinear', s1v2), 5)
        return ml.ml_return_n(_nargout, err, lin)
