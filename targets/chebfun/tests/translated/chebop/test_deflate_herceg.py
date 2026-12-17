"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_deflate_herceg.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_deflate_herceg(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    d = ml.ml_horzcat(0, 1)
    ep = 0.25
    N = chebop((lambda ep=ep: (lambda x, u: ml.ml_add(ml.ml_mtimes(ml.ml_neg(ml.ml_mpower(ep, 2)), ml.diff(u, 2)), ml.ml_times(ml.ml_sub(ml.ml_add(ml.ml_power(u, 2), u), 0.75), ml.ml_sub(ml.ml_add(ml.ml_power(u, 2), u), 3.75)))))(), d)
    N = ml.ml_setfield(N, 'bc', 0)
    x = chebfun('x', d)
    u0 = ml.ml_mtimes(0, x)
    N = ml.ml_setfield(N, 'init', u0)
    r0 = ml.ml_mldivide(N, 0)
    Ndef = ml.ml_dispatch('deflate', N, r0, 1, 0)
    r1 = ml.ml_mldivide(Ndef, 0)
    Ndef = ml.ml_dispatch('deflate', N, ml.ml_horzcat(r0, r1), 1, 0)
    r2 = ml.ml_mldivide(Ndef, 0)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(N, r0)), 1e-9)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(N, r1)), 1e-9)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(N, r2)), 1e-9))), 1, 1)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_sub(r0, r1)), 0.1)) and ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_sub(r0, r2)), 0.1)))) and ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_sub(r1, r2)), 0.1))), 1, 2)
    return pass_
