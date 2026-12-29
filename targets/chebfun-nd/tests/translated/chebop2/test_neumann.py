"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_neumann.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_neumann(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    d = ml.ml_horzcat(ml.ml_neg(2), 3, ml.ml_neg(1), 1)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_dispatch('laplacian', u)), '@(u)laplacian(u)'), d)
    N = ml.ml_setfield(N, 'lbc', ml.ml_anon((lambda y: y), '@(y)y'))
    N = ml.ml_setfield(N, 'rbc', ml.ml_anon((lambda y: ml.ml_mtimes(2, y)), '@(y)2*y'))
    N = ml.ml_setfield(N, 'ubc', (lambda d=d: ml.ml_anon((lambda x: ml.ml_add(ml.ml_mrdivide(ml.ml_sub(x, ml.ml_get(d, 1)), ml.ml_sub(ml.ml_get(d, 2), ml.ml_get(d, 1))), 1)), '@(x)(x-d(1))/(d(2)-d(1))+1'))())
    N = ml.ml_setfield(N, 'dbc', (lambda d=d: ml.ml_anon((lambda x, u: ml.ml_sub(ml.diff(u), ml.ml_add(ml.ml_mrdivide(ml.ml_sub(x, ml.ml_get(d, 1)), ml.ml_sub(ml.ml_get(d, 2), ml.ml_get(d, 1))), 1))), '@(x,u)diff(u)-((x-d(1))/(d(2)-d(1))+1)'))())
    u = ml.ml_mldivide(N, 0)
    x = ml.ml_transpose(chebfun('x', ml.ml_get(d, ml.ml_colon(1, 2))))
    uy = ml.diff(u, 1, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, ml.ML_COLON, ml.ml_get(d, 4)), ml.ml_transpose(ml.ml_getfield(N, 'ubc')))), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, ml.ml_get(d, 2), ml.ML_COLON), ml.ml_getfield(N, 'rbc'))), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(uy, ml.ML_COLON, ml.ml_get(d, 3)), ml.ml_add(ml.ml_mrdivide(ml.ml_sub(x, ml.ml_get(d, 1)), ml.ml_sub(ml.ml_get(d, 2), ml.ml_get(d, 1))), 1))), ml.ml_mtimes(5, tol)), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, ml.ml_get(d, 1), ml.ML_COLON), ml.ml_getfield(N, 'lbc'))), tol), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_dispatch('laplacian', u)), ml.ml_mtimes(400, tol)), 5)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_dispatch('laplacian', u)), '@(u)laplacian(u)'), ml.ml_horzcat(0, 1, 0, 1))
    N = ml.ml_setfield(N, 'ubc', 0)
    N = ml.ml_setfield(N, 'rbc', 0)
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'dbc', ml.ml_anon((lambda x, u: ml.ml_sub(ml.diff(u), ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)))), '@(x,u)diff(u)-sin(2*pi*x)'))
    u = ml.ml_mldivide(N, 0)
    dudx = ml.ml_dispatch('diffy', u)
    bc = chebfun(ml.ml_anon((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), '@(x)sin(2*pi*x)'), ml.ml_horzcat(0, 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(dudx, ml.ML_COLON, 0), ml.ml_ctranspose(bc))), ml.ml_mtimes(10, tol)), 6)
    return pass_
