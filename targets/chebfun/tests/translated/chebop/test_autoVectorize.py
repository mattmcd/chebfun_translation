"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_autoVectorize.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_autoVectorize() -> Any:
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    d = ml.ml_horzcat(0, 1)
    x = chebfun((lambda x: x), d)
    f = ml.exp(ml.sin(ml.ml_mtimes(4, x)))
    g = ml.ml_power(ml.cos(ml.ml_power(x, 2)), 2)
    h = ml.ml_rdivide(1, ml.ml_add(5, ml.ml_power(x, 2)))
    u = ml.sin(ml.ml_mtimes(5, ml.ml_power(x, 2)))
    v = ml.exp(ml.ml_mrdivide(x, 2))
    a = 5
    b = ml.ml_mtimes(4, ml.pi)
    c = ml.ml_mtimes(ml.ml_neg(5), ml.exp(1))
    fun = (lambda a=a: (lambda u: ml.ml_add(ml.ml_sub(ml.diff(u, 2), ml.ml_mtimes(ml.ml_mtimes(a, ml.ml_sub(1, ml.ml_mpower(u, 2))), ml.diff(u))), u)))()
    N = chebop(fun, d)
    N = ml.ml_setfield(N, 'lbc', (lambda u: ml.ml_vertcat(ml.ml_sub(u, 2), ml.diff(u))))
    try:
        u = ml.ml_mldivide(N, 0)
        pass_ = ml.ml_set(pass_, 1, 1)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, 0, 1)
    fun = (lambda f=f: (lambda x, u: ml.ml_add(ml.ml_sub(ml.diff(u, 2), ml.ml_mtimes(ml.ml_mtimes(f, ml.ml_sub(1, ml.ml_mpower(u, 2))), ml.diff(u))), u)))()
    N = chebop(d)
    N = ml.ml_setfield(N, 'op', fun)
    N = ml.ml_setfield(N, 'lbc', (lambda u: ml.ml_vertcat(ml.ml_sub(u, 2), ml.diff(u))))
    try:
        u = ml.ml_mldivide(N, 0)
        pass_ = ml.ml_set(pass_, 1, 2)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, 0, 2)
    fun = (lambda a=a: (lambda u: ml.ml_add(ml.ml_sub(ml.diff(u, 2), ml.ml_mtimes(ml.ml_mtimes(a, ml.ml_sub(1, ml.ml_mpower(u, 2))), ml.diff(u))), u)))()
    N = chebop(fun, d)
    N = ml.ml_setfield(N, 'bc', (lambda x, u: ml.ml_vertcat(ml.ml_sub(ml.ml_get(u, 0), 2), ml.ml_sub(ml.ml_get(u, 1), 3))))
    try:
        u = ml.ml_mldivide(N, 0)
        pass_ = ml.ml_set(pass_, 1, 3)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, 0, 3)
    fun = (lambda f=f: (lambda x, u: ml.ml_add(ml.ml_sub(ml.diff(u, 2), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(0.2, f), ml.ml_sub(1, ml.ml_mpower(u, 2))), ml.diff(u))), u)))()
    N = chebop(d)
    N = ml.ml_setfield(N, 'op', fun)
    N = ml.ml_setfield(N, 'bc', (lambda x, u: ml.ml_vertcat(ml.ml_sub(ml.ml_get(u, 0), 2), ml.ml_sub(ml.ml_get(u, 1), 3))))
    try:
        u = ml.ml_mldivide(N, 0)
        pass_ = ml.ml_set(pass_, 1, 4)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, 0, 4)
    fun = (lambda a=a: (lambda x, u, v: ml.ml_vertcat(ml.ml_sub(ml.diff(u, 2), ml.ml_mtimes(ml.ml_mtimes(a, ml.ml_mpower(u, 2)), ml.diff(v))), ml.ml_add(ml.diff(v, 2), ml.ml_mrdivide(ml.diff(u), ml.ml_mpower(ml.ml_add(v, 2), 2))))))()
    N = chebop(fun, d)
    N = ml.ml_setfield(N, 'bc', (lambda x, u, v: ml.ml_vertcat(ml.ml_sub(ml.ml_get(u, 0), 2), ml.ml_sub(ml.ml_get(u, 1), 3), ml.ml_sub(ml.ml_get(v, 0), 1), ml.ml_sub(ml.ml_mtimes(ml.ml_get(v, 1), ml.feval(ml.diff(u), 1)), 17.909))))
    u0 = chebfun(ml.ml_ctranspose(ml.ml_horzcat(2.0000, 1.5059, 1.2210, 2.0354, 3.0000)), d)
    v0 = chebfun(ml.ml_vertcat(1, 2), d)
    N = ml.ml_setfield(N, 'init', ml.ml_vertcat(u0, v0))
    try:
        uv = ml.ml_mldivide(N, 0)
        pass_ = ml.ml_set(pass_, 1, 5)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, 0, 5)
    fun = (lambda u: ml.ml_sub(ml.diff(u, 2), ml.ml_mtimes(u, ml.diff(u))))
    N = chebop(d)
    N = ml.ml_setfield(N, 'vectorize', ml.false)
    N = ml.ml_setfield(N, 'op', fun)
    N = ml.ml_setfield(N, 'bc', (lambda x, u: ml.ml_vertcat(ml.ml_sub(ml.ml_get(u, 0), 2), ml.ml_sub(ml.ml_get(u, 1), 3))))
    try:
        u = ml.ml_mldivide(N, 0)
        pass_ = ml.ml_set(pass_, 0, 6)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:ADCHEBFUN:mtimes:dims'), 6)
    return pass_
