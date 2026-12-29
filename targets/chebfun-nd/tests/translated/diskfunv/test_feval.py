"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfunv/test_feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_feval() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    ml.rng(9)
    f = ml.ml_anon((lambda x, y: ml.ml_add(ml.sin(ml.ml_add(x, y)), 1)), '@(x,y)sin(x+y)+1')
    g = ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(ml.ml_add(x, y)), 1)), '@(x,y)cos(x+y)+1')
    u = diskfunv(f, g)
    uexact = (lambda f=f, g=g: ml.ml_anon((lambda x, y: ml.ml_horzcat(ml.ml_get(f, x, y), ml.ml_get(g, x, y))), '@(x,y)[f(x,y)g(x,y)]'))()
    x = ml.rand(1, 2)
    x = ml.ml_mrdivide(x, ml.sqrt(ml.sum(ml.ml_power(x, 2))))
    y = ml.ml_get(x, 1, 2)
    x = ml.ml_get(x, 1, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, x, y), ml.ml_ctranspose(ml.ml_get(uexact, x, y))), ml.inf), tol), 1)
    x = ml.rand(10, 2)
    nrm = ml.sqrt(ml.sum(ml.ml_power(x, 2), 2))
    y = ml.ml_rdivide(ml.ml_get(x, ml.ML_COLON, 2), nrm)
    x = ml.ml_rdivide(ml.ml_get(x, ml.ML_COLON, 1), nrm)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, x, y), ml.ml_ctranspose(ml.ml_get(uexact, x, y))), ml.inf), tol), 2)
    f = ml.ml_anon((lambda x, y: ml.ml_add(ml.sin(ml.ml_add(x, y)), 1)), '@(x,y)sin(x+y)+1')
    g = ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(ml.ml_add(x, y)), 1)), '@(x,y)cos(x+y)+1')
    u = diskfunv(f, g)
    f = redefine_function_handle(f)
    g = redefine_function_handle(g)
    uexact = (lambda f=f, g=g: ml.ml_anon((lambda t, r: ml.ml_horzcat(ml.ml_get(f, t, r), ml.ml_get(g, t, r))), '@(t,r)[f(t,r)g(t,r)]'))()
    th = ml.ml_sub(ml.ml_mtimes(2, ml.rand()), 1)
    rad = ml.ml_mtimes(ml.pi, ml.ml_sub(ml.ml_mtimes(2, ml.rand()), 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, th, rad, 'polar'), ml.ml_ctranspose(ml.ml_get(uexact, th, rad))), ml.inf), tol), 3)
    th = ml.ml_mtimes(ml.pi, ml.ml_sub(ml.ml_mtimes(2, ml.rand(10, 1)), 1))
    rad = ml.ml_sub(ml.ml_mtimes(2, ml.rand(10, 1)), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, th, rad, 'polar'), ml.ml_ctranspose(ml.ml_get(uexact, th, rad))), ml.inf), tol), 4)
    try:
        y = ml.ml_get(u, 1, 2)
        pass_ = ml.ml_set_cow(pass_, ml.false, 5)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:DISKFUN:FEVAL:pointsNotOnDisk'), 5)
    return pass_

def redefine_function_handle(f: Any = _UNSET) -> Any:
    f = (lambda f=f: ml.ml_anon((lambda th, r: diskfun.pol2cartf(f, th, r)), '@(th,r)diskfun.pol2cartf(f,th,r)'))()
    return f
