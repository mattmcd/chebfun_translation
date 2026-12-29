"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_advectionDiffusion2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')
pdeset = LazySymbol('chebfun_target.translated.pdeset', 'pdeset')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_advectionDiffusion2(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    bc = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e10, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    N = chebop2(ml.ml_anon((lambda u: ml.ml_sub(ml.ml_sub(ml.diff(u, 1, 1), ml.ml_mtimes(0.3, ml.diff(u, 2, 2))), ml.ml_mtimes(10, ml.diff(u, 1, 2)))), '@(u)diff(u,1,1)-.3*diff(u,2,2)-10*diff(u,1,2)'), ml.ml_horzcat(ml.ml_neg(1), 1, 0, 0.25))
    N = ml.ml_setfield(N, 'dbc', chebfun(ml.ml_anon((lambda x: ml.exp(ml.ml_rdivide(ml.ml_mtimes(ml.ml_neg(10), ml.ml_power(x, 4)), ml.ml_sub(1, ml.ml_power(x, 2))))), '@(x)exp(-10*x.^4./(1-x.^2))')))
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'rbc', 0)
    u = ml.ml_mldivide(N, 0)
    f = chebfun(ml.ml_anon((lambda x: ml.exp(ml.ml_rdivide(ml.ml_mtimes(ml.ml_neg(10), ml.ml_power(x, 4)), ml.ml_sub(1, ml.ml_power(x, 2))))), '@(x)exp(-10*x.^4./(1-x.^2))'), ml.ml_horzcat(ml.ml_neg(1), 1))
    bc = ml.ml_setfield(bc, 'left', 0)
    bc = ml.ml_setfield(bc, 'right', 0)
    opts = pdeset('plot', 'off')
    uu = ml.ml_dispatch('pde15s', ml.ml_anon((lambda t, x, u: ml.ml_add(ml.ml_mtimes(0.3, ml.diff(u, 2)), ml.ml_mtimes(10, ml.diff(u)))), '@(t,x,u).3*diff(u,2)+10*diff(u)'), ml.ml_colon(0, 0.25, 0.005), f, bc, opts)
    k = 1
    j = 1
    for t in ml.ml_iter(ml.ml_colon(0, 0.25, 0.005)):
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, ml.ML_COLON, t), ml.ml_transpose(ml.ml_get(uu, ml.ML_COLON, k)))), ml.ml_mtimes(2, tol)), j)
        j = ml.ml_add(j, 1)
        k = ml.ml_add(k, 1)
    return pass_
