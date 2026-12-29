"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spinop/test_spin.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spin = LazySymbol('chebfun_nd.translated.spin', 'spin')
spinop = LazySymbol('chebfun_nd.translated.spinop._class', 'spinop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_spin() -> Any:
    pass_ = ml.ml_empty()
    tol = 1e-6
    S = spinop('AC')
    N = 256
    dt = 1e-1
    u = spin(S, N, dt, 'plot', 'off')
    v = spin(S, N, ml.ml_mrdivide(dt, 2), 'plot', 'off')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_mrdivide(ml.norm(ml.ml_sub(u, v), ml.inf), ml.norm(v, ml.inf)), tol), 1)
    S = spinop('CH')
    N = 256
    dt = 2e-2
    u = spin(S, N, dt, 'plot', 'off')
    v = spin(S, N, ml.ml_mrdivide(dt, 2), 'plot', 'off')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_mrdivide(ml.norm(ml.ml_sub(u, v), ml.inf), ml.norm(v, ml.inf)), tol), 2)
    return pass_
