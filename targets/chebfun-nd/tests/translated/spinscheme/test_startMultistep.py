"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spinscheme/test_startMultistep.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spin = LazySymbol('chebfun_nd.translated.spin', 'spin')
spin2 = LazySymbol('chebfun_nd.translated.spin2', 'spin2')
spinop = LazySymbol('chebfun_nd.translated.spinop._class', 'spinop')
spinop2 = LazySymbol('chebfun_nd.translated.spinop2._class', 'spinop2')
spinopsphere = LazySymbol('chebfun_nd.translated.spinopsphere._class', 'spinopsphere')
spinsphere = LazySymbol('chebfun_nd.translated.spinsphere', 'spinsphere')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_startMultistep() -> Any:
    pass_ = ml.ml_empty()
    S = ml.ml_empty()
    tol = 1e-10
    S = spinop('KDV')
    dt = 1e-7
    N = 256
    S = ml.ml_setfield(S, 'tspan', ml.ml_horzcat(0, ml.ml_mtimes(10, dt)))
    umulti = spin(S, N, dt, 'plot', 'off', 'scheme', 'pecec736')
    u = spin(S, N, dt, 'plot', 'off', 'scheme', 'etdrk4')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_mrdivide(ml.norm(ml.ml_sub(u, umulti), ml.inf), ml.norm(u, ml.inf)), tol), 1)
    S = spinop2('GS')
    dt = 1e-2
    N = 64
    S = ml.ml_setfield(S, 'tspan', ml.ml_horzcat(0, ml.ml_mtimes(10, dt)))
    u = spin2(S, N, dt, 'plot', 'off', 'scheme', 'etdrk4')
    umulti = spin2(S, N, dt, 'plot', 'off', 'scheme', 'pecec736')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_mrdivide(ml.norm(ml.ml_sub(u, umulti), ml.inf), ml.norm(u, ml.inf)), tol), 2)
    S = spinopsphere('AC')
    dt = 5e-4
    N = 128
    S = ml.ml_setfield(S, 'tspan', ml.ml_horzcat(0, ml.ml_mtimes(10, dt)))
    u = spinsphere(S, N, dt, 'plot', 'off', 'scheme', 'lirk4')
    umulti = spinsphere(S, N, dt, 'plot', 'off', 'scheme', 'imexbdf4')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_mrdivide(ml.norm(ml.ml_sub(u, umulti), ml.inf), ml.norm(u, ml.inf)), tol), 3)
    return pass_
