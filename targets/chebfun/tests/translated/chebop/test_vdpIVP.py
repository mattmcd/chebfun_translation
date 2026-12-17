"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_vdpIVP.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_vdpIVP(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    err = ml.ml_empty()
    vdpFun = (lambda mu: (lambda mu=mu: (lambda u: ml.ml_add(ml.ml_sub(ml.diff(u, 2), ml.ml_times(ml.ml_times(mu, ml.ml_sub(1, ml.ml_power(u, 2))), ml.diff(u))), u)))())
    dom = ml.ml_horzcat(0, 10)
    bcFun = (lambda u: ml.ml_vertcat(ml.ml_sub(u, 2), ml.diff(u)))
    opts = ml.odeset('abstol', ml.ml_mtimes(1e5, ml.eps), 'reltol', ml.ml_mtimes(100, ml.eps))
    tol = 1e-10
    N = chebop(ml.ml_get(vdpFun, 1), dom)
    N = ml.ml_setfield(N, 'lbc', bcFun)
    u = ml.ml_mldivide(N, 0)
    uend = ml.ml_get(u, ml.ml_get(dom, ml.ml_end(dom, 0, 1)))
    sol = ml.ode45(vdp1, dom, ml.ml_horzcat(2, 0), opts)
    yend = ml.deval(sol, ml.ml_get(dom, ml.ml_end(dom, 0, 1)))
    yend = ml.ml_get(yend, 1)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(uend, yend)), 1)
    N = chebop(ml.ml_get(vdpFun, 1000), dom)
    N = ml.ml_setfield(N, 'lbc', bcFun)
    u = ml.ml_mldivide(N, 0)
    uend = ml.ml_get(u, ml.ml_get(dom, ml.ml_end(dom, 0, 1)))
    sol = ml.ode45(vdp1000, dom, ml.ml_horzcat(2, 0), opts)
    yend = ml.deval(sol, ml.ml_get(dom, ml.ml_end(dom, 0, 1)))
    yend = ml.ml_get(yend, 1)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(uend, yend)), 2)
    pass_ = ml.ml_lt(err, tol)
    return pass_
