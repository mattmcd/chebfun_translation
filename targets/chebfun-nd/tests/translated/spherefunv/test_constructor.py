"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefunv/test_constructor.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_constructor() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(2e3, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    u = redefine_function_handle(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)), ml.ml_power(z, 2))), '@(x,y,z)x.^2+y.^2+z.^2'))
    v = u
    w = u
    f = spherefunv(u, v, w)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, u, v, w), tol), 1)
    u = redefine_function_handle(ml.ml_anon((lambda x, y, z: ml.exp(ml.ml_neg(ml.cos(ml.ml_mtimes(ml.pi, ml.ml_add(ml.ml_add(x, y), z)))))), '@(x,y,z)exp(-cos(pi*(x+y+z)))'))
    v = redefine_function_handle(ml.ml_anon((lambda x, y, z: ml.ml_times(x, ml.sin(ml.ml_times(x, y)))), '@(x,y,z)x.*sin(x.*y)'))
    w = redefine_function_handle(ml.ml_anon((lambda x, y, z: ml.ml_add(1, ml.exp(ml.ml_times(x, ml.cos(ml.ml_times(x, y)))))), '@(x,y,z)1+exp(x.*cos(x.*y))'))
    f = spherefunv(u, v, w)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, u, v, w), tol), 2)
    u = redefine_function_handle(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(x, y), z)), '@(x,y,z)x.*y.*z'))
    uv = redefine_function_handle(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(ml.ml_mtimes(x, y), z)), '@(x,y,z)x*y*z'))
    f = spherefunv(u, u, u)
    g = spherefunv(uv, uv, uv, 'vectorize')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 3)
    u = ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x')
    try:
        g = spherefunv(u)
        pass_ = ml.ml_set_cow(pass_, ml.false, 4)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:SPHEREFUNV:spherefunv:arrayValued'), 4)
    try:
        g = spherefunv(u, u)
        pass_ = ml.ml_set_cow(pass_, ml.false, 5)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:SPHEREFUNV:spherefunv:arrayValued'), 5)
    try:
        g = spherefunv(u, u, u, u)
        pass_ = ml.ml_set_cow(pass_, ml.false, 6)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:SPHEREFUNV:spherefunv:arrayValued'), 6)
    return pass_

def redefine_function_handle(f: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.ml_eq(ml.nargin(f), 3)):
        f = (lambda f=f: ml.ml_anon((lambda lam, th: spherefun.sphf2cartf(f, lam, th, 0)), '@(lam,th)spherefun.sphf2cartf(f,lam,th,0)'))()
    return f

def SampleError(h: Any = _UNSET, u: Any = _UNSET, v: Any = _UNSET, w: Any = _UNSET) -> Any:
    sample_error = ml.ml_empty()
    m = 13
    n = m
    _out_0, _out_1 = ml.ml_call_nargout(2, getPoints, m, n)
    x = _out_0
    y = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
    L2 = _out_0
    T2 = _out_1
    H = ml.ml_get(h, ml.ml_get(L2, ml.ML_COLON), ml.ml_get(T2, ml.ML_COLON))
    U = ml.ml_vertcat(ml.ml_transpose(ml.ml_get(u, ml.ml_get(L2, ml.ML_COLON), ml.ml_get(T2, ml.ML_COLON))), ml.ml_transpose(ml.ml_get(v, ml.ml_get(L2, ml.ML_COLON), ml.ml_get(T2, ml.ML_COLON))), ml.ml_transpose(ml.ml_get(w, ml.ml_get(L2, ml.ML_COLON), ml.ml_get(T2, ml.ML_COLON))))
    sample_error = ml.norm(ml.ml_sub(ml.ml_get(H, ml.ML_COLON), ml.ml_get(U, ml.ML_COLON)), ml.inf)
    return sample_error

def getPoints(m: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        y = ml.ml_empty()
        x = trigpts(ml.ml_mtimes(2, n), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
        y = ml.ml_transpose(ml.linspace(0, ml.pi, m))
        return ml.ml_return_n(_nargout, x, y)
