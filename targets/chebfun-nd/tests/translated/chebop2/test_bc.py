"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_bc.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_bc(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    tol = 1e-14
    op = ml.ml_anon((lambda u: ml.ml_dispatch('laplacian', u)), '@(u)laplacian(u)')
    N = chebop2(op)
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'rbc', 0)
    N = ml.ml_setfield(N, 'ubc', 0)
    N = ml.ml_setfield(N, 'dbc', 0)
    exact = ml.ml_mldivide(N, 1)
    op = ml.ml_anon((lambda u: ml.ml_dispatch('laplacian', u)), '@(u)laplacian(u)')
    N = chebop2(op)
    N = ml.ml_setfield(N, 'bc', 0)
    u = ml.ml_mldivide(N, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), tol), 1)
    return pass_
