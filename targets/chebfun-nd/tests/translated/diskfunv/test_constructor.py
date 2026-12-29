"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfunv/test_constructor.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_constructor() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(2e3, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    u = redefine_function_handle(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2))), '@(x,y)x.^2+y.^2'))
    v = u
    f = diskfunv(u, v, 'polar')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, u, v), tol), 1)
    u2 = ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2))), '@(x,y)x.^2+y.^2')
    f = diskfunv(u2, u2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, u, v), tol), 2)
    u = redefine_function_handle(ml.ml_anon((lambda x, y: ml.exp(ml.ml_neg(ml.cos(ml.ml_mtimes(ml.pi, ml.ml_add(x, y)))))), '@(x,y)exp(-cos(pi*(x+y)))'))
    v = redefine_function_handle(ml.ml_anon((lambda x, y: ml.ml_times(x, ml.sin(ml.ml_times(x, y)))), '@(x,y)x.*sin(x.*y)'))
    f = diskfunv(u, v, 'polar')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, u, v), tol), 3)
    u = redefine_function_handle(ml.ml_anon((lambda x, y: ml.ml_times(x, y)), '@(x,y)x.*y'))
    uv = redefine_function_handle(ml.ml_anon((lambda x, y: ml.ml_mtimes(x, y)), '@(x,y)x*y'))
    f = diskfunv(u, u)
    g = diskfunv(uv, uv, 'vectorize')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 4)
    u = ml.ml_anon((lambda t, r: ml.ml_times(r, ml.cos(t))), '@(t,r)r.*cos(t)')
    uv = ml.ml_anon((lambda t, r: ml.ml_mtimes(r, ml.cos(t))), '@(t,r)r*cos(t)')
    f = diskfunv(u, u, 'polar')
    g = diskfunv(uv, uv, 'vectorize', 'polar')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 5)
    u = ml.ml_anon((lambda x, y: x), '@(x,y)x')
    try:
        g = diskfunv(u)
        pass_ = ml.ml_set_cow(pass_, ml.false, 6)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:DISKFUNV:diskfunv:arrayValued'), 6)
    try:
        g = diskfunv(u, u, u)
        pass_ = ml.ml_set_cow(pass_, ml.false, 7)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:DISKFUNV:diskfunv:arrayValued'), 7)
    try:
        g = diskfunv(u, 'polar')
        pass_ = ml.ml_set_cow(pass_, ml.false, 8)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:DISKFUNV:diskfunv:arrayValued'), 8)
    return pass_

def SampleError(h: Any = _UNSET, u: Any = _UNSET, v: Any = _UNSET) -> Any:
    sample_error = ml.ml_empty()
    m = 13
    n = m
    _out_0, _out_1 = ml.ml_call_nargout(2, getPoints, m, n)
    x = _out_0
    y = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
    t = _out_0
    r = _out_1
    H = ml.ml_get(h, ml.ml_get(t, ml.ML_COLON), ml.ml_get(r, ml.ML_COLON), 'polar')
    U = ml.ml_vertcat(ml.ml_transpose(ml.ml_get(u, ml.ml_get(t, ml.ML_COLON), ml.ml_get(r, ml.ML_COLON))), ml.ml_transpose(ml.ml_get(v, ml.ml_get(t, ml.ML_COLON), ml.ml_get(r, ml.ML_COLON))))
    sample_error = ml.norm(ml.ml_sub(ml.ml_get(H, ml.ML_COLON), ml.ml_get(U, ml.ML_COLON)), ml.inf)
    return sample_error

def getPoints(m: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        y = ml.ml_empty()
        x = trigpts(ml.ml_mtimes(2, n), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
        y = chebpts(m)
        y = ml.ml_get(y, ml.ml_colon(ml.ceil(ml.ml_mrdivide(m, 2)), ml.ml_end(y, 0, 1)))
        return ml.ml_return_n(_nargout, x, y)

def redefine_function_handle(f: Any = _UNSET) -> Any:
    f = (lambda f=f: ml.ml_anon((lambda th, r: diskfun.pol2cartf(f, th, r)), '@(th,r)diskfun.pol2cartf(f,th,r)'))()
    return f
