"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_heatequation.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
pdeset = LazySymbol('chebfun_target.translated.pdeset', 'pdeset')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_heatequation(prefs: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (prefs,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    bc = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        prefs = chebfunpref()
    tol = ml.ml_mtimes(1e10, ml.ml_getfield(ml.ml_getfield(prefs, 'techPrefs'), 'chebfuneps'))
    d = ml.ml_horzcat(ml.ml_neg(1), 1, 0, 1)
    k = 1
    N = chebop2((lambda k=k: ml.ml_anon((lambda u: ml.ml_sub(ml.diff(u, 1, 1), ml.ml_mtimes(k, ml.diff(u, 2, 2)))), '@(u)diff(u,1,1)-k*diff(u,2,2)'))(), d)
    N = ml.ml_setfield(N, 'dbc', ml.ml_anon((lambda x: ml.ml_times(ml.ml_neg(ml.ml_add(x, 1)), ml.ml_sub(x, 1))), '@(x)-(x+1).*(x-1)'))
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'rbc', 0)
    u = ml.ml_mldivide(N, 0)
    d = ml.ml_horzcat(ml.ml_neg(1), 1, 0, 1.5)
    k = 1
    N = chebop2((lambda k=k: ml.ml_anon((lambda u: ml.ml_sub(ml.diff(u, 1, 1), ml.ml_mtimes(k, ml.diff(u, 2, 2)))), '@(u)diff(u,1,1)-k*diff(u,2,2)'))(), d)
    N = ml.ml_setfield(N, 'dbc', ml.ml_anon((lambda x: ml.ml_times(ml.ml_neg(ml.ml_add(x, 1)), ml.ml_sub(x, 1))), '@(x)-(x+1).*(x-1)'))
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'rbc', 0)
    v = ml.ml_mldivide(N, 0)
    d = ml.ml_horzcat(ml.ml_neg(1), 1, 0, 1)
    x = chebpts(100, ml.ml_get(d, ml.ml_colon(1, 2)))
    y = chebpts(100, ml.ml_get(d, ml.ml_colon(3, 4)))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
    xx = _out_0
    yy = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, xx, yy), ml.ml_get(v, xx, yy)), ml.inf), ml.ml_mtimes(500, tol)), 1)
    k = 2
    f = chebfun2(ml.ml_anon((lambda x, t: ml.exp(ml.ml_mtimes(ml.ml_neg(40), ml.ml_power(x, 2)))), '@(x,t)exp(-40*x.^2)'), ml.ml_horzcat(ml.ml_neg(1), 1, 0, 1))
    bc = ml.ml_setfield(bc, 'left', 0)
    bc = ml.ml_setfield(bc, 'right', 0)
    opts = pdeset('plot', 'off')
    uu = ml.ml_dispatch('pde15s', (lambda k=k: ml.ml_anon((lambda x, t, u: ml.ml_mtimes(k, ml.diff(u, 2))), '@(x,t,u)k*diff(u,2)'))(), ml.ml_colon(0, 1, 0.1), ml.ml_get(f, ml.ML_COLON, 0), bc, opts)
    d = ml.ml_horzcat(ml.ml_neg(1), 1, 0, 1)
    N = chebop2((lambda k=k: ml.ml_anon((lambda u: ml.ml_sub(ml.diff(u, 1, 1), ml.ml_mtimes(k, ml.diff(u, 2, 2)))), '@(u)diff(u,1,1)-k*diff(u,2,2)'))(), d)
    N = ml.ml_setfield(N, 'dbc', ml.ml_get(f, ml.ML_COLON, 0))
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'rbc', 0)
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(uu, ml.ML_COLON, ml.ml_end(uu, 1, 2)), ml.ml_transpose(ml.ml_get(u, ml.ML_COLON, 1)))), tol), 2)
    d = ml.ml_horzcat(ml.ml_neg(1), 1, 0, 1)
    k = ml.pi
    f = chebfun2(ml.ml_anon((lambda x, t: ml.exp(ml.ml_mtimes(ml.ml_neg(40), ml.ml_power(x, 2)))), '@(x,t)exp(-40*x.^2)'), d)
    bc = ml.ml_setfield(bc, 'left', 0)
    bc = ml.ml_setfield(bc, 'right', 0)
    opts = pdeset('plot', 'off')
    uu = ml.ml_dispatch('pde15s', (lambda k=k: ml.ml_anon((lambda x, t, u: ml.ml_mtimes(k, ml.diff(u, 2))), '@(x,t,u)k*diff(u,2)'))(), ml.ml_colon(0, 1, 0.1), ml.ml_get(f, ml.ML_COLON, 0), bc, opts)
    N = chebop2((lambda k=k: ml.ml_anon((lambda u: ml.ml_sub(ml.diff(u, 1, 1), ml.ml_mtimes(k, ml.diff(u, 2, 2)))), '@(u)diff(u,1,1)-k*diff(u,2,2)'))(), d)
    N = ml.ml_setfield(N, 'dbc', ml.ml_get(f, ml.ML_COLON, 0))
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'rbc', 0)
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(uu, ml.ML_COLON, ml.ml_end(uu, 1, 2)), ml.ml_transpose(ml.ml_get(u, ml.ML_COLON, 1)))), tol), 3)
    d = ml.ml_horzcat(ml.ml_neg(2), 2, 0, 1)
    k = 1
    f = chebfun2(ml.ml_anon((lambda x, t: ml.exp(ml.ml_mtimes(ml.ml_neg(40), ml.ml_power(x, 2)))), '@(x,t)exp(-40*x.^2)'), d)
    bc = ml.ml_setfield(bc, 'left', 0)
    bc = ml.ml_setfield(bc, 'right', 0)
    opts = pdeset('plot', 'off')
    uu = ml.ml_dispatch('pde15s', (lambda k=k: ml.ml_anon((lambda x, t, u: ml.ml_mtimes(k, ml.diff(u, 2))), '@(x,t,u)k*diff(u,2)'))(), ml.ml_colon(0, 1, 0.1), ml.ml_get(f, ml.ML_COLON, 0), bc, opts)
    N = chebop2((lambda k=k: ml.ml_anon((lambda u: ml.ml_sub(ml.diff(u, 1, 1), ml.ml_mtimes(k, ml.diff(u, 2, 2)))), '@(u)diff(u,1,1)-k*diff(u,2,2)'))(), d)
    N = ml.ml_setfield(N, 'dbc', ml.ml_get(f, ml.ML_COLON, 0))
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'rbc', 0)
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(uu, ml.ML_COLON, ml.ml_end(uu, 1, 2)), ml.ml_transpose(ml.ml_get(u, ml.ML_COLON, 1)))), tol), 4)
    return pass_
