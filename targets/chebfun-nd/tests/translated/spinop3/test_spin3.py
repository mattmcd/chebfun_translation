"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spinop3/test_spin3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spin3 = LazySymbol('chebfun_nd.translated.spin3', 'spin3')
spinop3 = LazySymbol('chebfun_nd.translated.spinop3._class', 'spinop3')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_spin3() -> Any:
    pass_ = ml.ml_empty()
    S = ml.ml_empty()
    tol = 1e-2
    S = spinop3('GL')
    S = ml.ml_setfield(S, 'tspan', ml.ml_mrdivide(ml.ml_getfield(S, 'tspan'), 10))
    N = 32
    dt = 1e-1
    s = ml.rng()
    u = spin3(S, N, dt, 'plot', 'off')
    ml.rng(s)
    v = spin3(S, N, ml.ml_mrdivide(dt, 2), 'plot', 'off')
    dom = ml.ml_getfield(S, 'domain')
    pts = trigtech.tensorGrid(ml.ml_horzcat(20, 20, 20), dom)
    xx = ml.ml_cell_get(pts, 1)
    yy = ml.ml_cell_get(pts, 2)
    zz = ml.ml_cell_get(pts, 3)
    scale = ml.max(ml.max(ml.max(ml.abs(ml.ml_get(v, xx, yy, zz)))))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_mrdivide(ml.max(ml.max(ml.max(ml.abs(ml.ml_sub(ml.ml_get(u, xx, yy, zz), ml.ml_get(v, xx, yy, zz)))))), scale), tol), 1)
    return pass_
