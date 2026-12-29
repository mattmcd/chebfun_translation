"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_domain.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_domain(prefs: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (prefs,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        prefs = chebfunpref()
    tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(prefs, 'techPrefs'), 'chebfuneps'))
    d = ml.ml_horzcat(ml.ml_neg(2), 2, ml.ml_neg(2), 2)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_add(ml.diff(u, 2, 1), ml.diff(u, 2, 2))), '@(u)diff(u,2,1)+diff(u,2,2)'), d)
    N = ml.ml_setfield(N, 'rbc', ml.ml_anon((lambda x: ml.ml_times(ml.ml_sub(2, x), ml.ml_add(2, x))), '@(x)(2-x).*(2+x)'))
    N = ml.ml_setfield(N, 'ubc', 0)
    N = ml.ml_setfield(N, 'dbc', 0)
    N = ml.ml_setfield(N, 'lbc', 0)
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, ml.ML_COLON, ml.ml_get(d, 3)), ml.ml_transpose(ml.ml_getfield(N, 'dbc')))), ml.ml_mtimes(10, tol)), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, ml.ML_COLON, ml.ml_get(d, 4)), ml.ml_transpose(ml.ml_getfield(N, 'ubc')))), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, ml.ml_get(d, 1), ml.ML_COLON), ml.ml_getfield(N, 'lbc'))), tol), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, ml.ml_get(d, 2), ml.ML_COLON), ml.ml_getfield(N, 'rbc'))), tol), 4)
    d = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.ml_mtimes(2, ml.pi), ml.ml_neg(2), 5)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_add(ml.diff(u, 2, 1), ml.diff(u, 2, 2))), '@(u)diff(u,2,1)+diff(u,2,2)'), d)
    N = ml.ml_setfield(N, 'rbc', 0)
    N = ml.ml_setfield(N, 'ubc', 0)
    N = ml.ml_setfield(N, 'dbc', ml.ml_anon((lambda x: ml.ml_times(ml.ml_add(x, ml.pi), ml.ml_sub(x, ml.ml_mtimes(2, ml.pi)))), '@(x)(x+pi).*(x-2*pi)'))
    N = ml.ml_setfield(N, 'lbc', 0)
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, ml.ML_COLON, ml.ml_get(d, 3)), ml.ml_transpose(ml.ml_getfield(N, 'dbc')))), ml.ml_mtimes(3, tol)), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, ml.ML_COLON, ml.ml_get(d, 4)), ml.ml_transpose(ml.ml_getfield(N, 'ubc')))), ml.ml_mtimes(2, tol)), 6)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, ml.ml_get(d, 1), ml.ML_COLON), ml.ml_getfield(N, 'lbc'))), ml.ml_mtimes(10, tol)), 7)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, ml.ml_get(d, 2), ml.ML_COLON), ml.ml_getfield(N, 'rbc'))), ml.ml_mtimes(10, tol)), 8)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_add(ml.diff(u, 2, 1), ml.diff(u, 2, 2))), '@(u)diff(u,2,1)+diff(u,2,2)'), d)
    bdy = ml.ml_anon((lambda x, y: ml.real(ml.exp(ml.ml_add(x, ml.ml_mtimes(1j, y))))), '@(x,y)real(exp(x+1i*y))')
    N = ml.ml_setfield(N, 'lbc', (lambda bdy=bdy, d=d: ml.ml_anon((lambda y: ml.ml_get(bdy, ml.ml_get(d, 1), y)), '@(y)bdy(d(1),y)'))())
    N = ml.ml_setfield(N, 'rbc', (lambda bdy=bdy, d=d: ml.ml_anon((lambda y: ml.ml_get(bdy, ml.ml_get(d, 2), y)), '@(y)bdy(d(2),y)'))())
    N = ml.ml_setfield(N, 'dbc', (lambda bdy=bdy, d=d: ml.ml_anon((lambda x: ml.ml_get(bdy, x, ml.ml_get(d, 3))), '@(x)bdy(x,d(3))'))())
    N = ml.ml_setfield(N, 'ubc', (lambda bdy=bdy, d=d: ml.ml_anon((lambda x: ml.ml_get(bdy, x, ml.ml_get(d, 4))), '@(x)bdy(x,d(4))'))())
    u = ml.ml_mldivide(N, 0)
    exact = chebfun2(bdy, d)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(exact, u)), ml.ml_mtimes(100, tol)), 9)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_dispatch('laplacian', u)), '@(u)laplacian(u)'), ml.ml_horzcat(0, 1, 0, ml.ml_mrdivide(ml.pi, 6)))
    N = ml.ml_setfield(N, 'ubc', 0)
    N = ml.ml_setfield(N, 'rbc', 0)
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'dbc', ml.ml_anon((lambda x, u: ml.ml_sub(ml.ml_add(u, ml.ml_mtimes(2.1, ml.diff(u))), ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)))), '@(x,u)u+2.1*diff(u)-sin(2*pi*x)'))
    u = ml.ml_mldivide(N, 0)
    dudx = ml.ml_add(u, ml.ml_mtimes(2.1, ml.ml_dispatch('diffy', u)))
    bc = chebfun(ml.ml_anon((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), '@(x)sin(2*pi*x)'), ml.ml_horzcat(0, 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(dudx, ml.ML_COLON, 0), ml.ml_ctranspose(bc))), ml.ml_mtimes(10, tol)), 10)
    return pass_
