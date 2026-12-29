"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spinopsphere/test_spinsphere.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
spinopsphere = LazySymbol('chebfun_nd.translated.spinopsphere._class', 'spinopsphere')
spinsphere = LazySymbol('chebfun_nd.translated.spinsphere', 'spinsphere')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_spinsphere() -> Any:
    pass_ = ml.ml_empty()
    S = ml.ml_empty()
    tol = 1e-2
    S = spinopsphere('AC')
    S = ml.ml_setfield(S, 'tspan', ml.ml_mrdivide(ml.ml_getfield(S, 'tspan'), 10))
    N = 128
    dt = 1e-1
    u = spinsphere(S, N, dt, 'plot', 'off')
    v = spinsphere(S, N, ml.ml_mrdivide(dt, 2), 'plot', 'off')
    dom = ml.ml_getfield(S, 'domain')
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, 2), 50))
    xx = _out_0
    yy = _out_1
    scale = ml.max(ml.max(ml.abs(ml.ml_get(v, xx, yy))))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_mrdivide(ml.max(ml.max(ml.abs(ml.ml_sub(ml.ml_get(u, xx, yy), ml.ml_get(v, xx, yy))))), scale), tol), 1)
    S = spinopsphere('GL')
    S = ml.ml_setfield(S, 'tspan', ml.ml_mrdivide(ml.ml_getfield(S, 'tspan'), 10))
    S = ml.ml_setfield(S, 'init', spherefun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_sub(ml.cosh(ml.ml_times(x, z)), y))), '@(x,y,z)cos(cosh(x.*z)-y)')))
    N = 128
    dt = 1e-1
    u = spinsphere(S, N, dt, 'plot', 'off')
    v = spinsphere(S, N, ml.ml_mrdivide(dt, 2), 'plot', 'off')
    dom = ml.ml_getfield(S, 'domain')
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, 2), 50))
    xx = _out_0
    yy = _out_1
    scale = ml.max(ml.max(ml.abs(ml.ml_get(v, xx, yy))))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_mrdivide(ml.max(ml.max(ml.abs(ml.ml_sub(ml.ml_get(u, xx, yy), ml.ml_get(v, xx, yy))))), scale), tol), 2)
    return pass_
