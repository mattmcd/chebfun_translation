"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_vectorizeOp.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_vectorizeOp() -> Any:
    pass_ = ml.ml_empty()
    d = ml.ml_horzcat(1, 3)
    x = chebfun((lambda x: x), d)
    f = ml.exp(ml.sin(ml.ml_mtimes(4, x)))
    g = ml.ml_power(ml.cos(ml.ml_power(x, 2)), 2)
    h = ml.ml_rdivide(1, ml.ml_add(5, ml.ml_power(x, 2)))
    u = ml.sin(ml.ml_mtimes(5, ml.ml_power(x, 2)))
    v = ml.exp(ml.ml_mrdivide(x, 2))
    b = ml.ml_mtimes(4, ml.pi)
    c = ml.ml_mtimes(ml.ml_neg(5), ml.exp(1))
    fun = (lambda b=b: (lambda u: ml.ml_add(ml.diff(u, 2), ml.ml_times(b, ml.ml_power(u, 3)))))()
    vecFun = chebop.vectorizeOp(fun)
    exactFun = fun
    pass_ = ml.ml_set(pass_, ml.strcmp(ml.func2str(exactFun), ml.func2str(vecFun)), 1, 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(exactFun, u), ml.ml_get(vecFun, u))), 0), 1, 2)
    fun = (lambda b=b: (lambda x, u: ml.ml_add(ml.diff(u, 2), ml.ml_times(b, ml.ml_power(u, 3)))))()
    vecFun = chebop.vectorizeOp(fun)
    exactFun = fun
    pass_ = ml.ml_set(pass_, ml.strcmp(ml.func2str(exactFun), ml.func2str(vecFun)), 2, 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(exactFun, x, u), ml.ml_get(vecFun, x, u))), 0), 2, 2)
    fun = (lambda b=b: (lambda u: ml.ml_add(ml.diff(u, 2), ml.ml_mtimes(b, ml.ml_mpower(u, 3)))))()
    vecFun = chebop.vectorizeOp(fun)
    exactFun = (lambda b=b: (lambda u: ml.ml_add(ml.diff(u, 2), ml.ml_times(b, ml.ml_power(u, 3)))))()
    pass_ = ml.ml_set(pass_, ml.strcmp(ml.func2str(exactFun), ml.func2str(vecFun)), 3, 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(exactFun, u), ml.ml_get(vecFun, u))), 0), 3, 2)
    fun = (lambda b=b: (lambda x, u: ml.ml_add(ml.diff(u, 2), ml.ml_mtimes(b, ml.ml_mpower(u, 3)))))()
    vecFun = chebop.vectorizeOp(fun)
    exactFun = (lambda b=b: (lambda x, u: ml.ml_add(ml.diff(u, 2), ml.ml_times(b, ml.ml_power(u, 3)))))()
    pass_ = ml.ml_set(pass_, ml.strcmp(ml.func2str(exactFun), ml.func2str(vecFun)), 4, 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(exactFun, x, u), ml.ml_get(vecFun, x, u))), 0), 4, 2)
    fun = (lambda f=f: (lambda u: ml.ml_add(ml.diff(u, 2), ml.ml_mtimes(f, ml.ml_mpower(u, 3)))))()
    vecFun = chebop.vectorizeOp(fun)
    exactFun = (lambda f=f: (lambda u: ml.ml_add(ml.diff(u, 2), ml.ml_times(f, ml.ml_power(u, 3)))))()
    pass_ = ml.ml_set(pass_, ml.strcmp(ml.func2str(exactFun), ml.func2str(vecFun)), 5, 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(exactFun, u), ml.ml_get(vecFun, u))), 0), 5, 2)
    fun = (lambda f=f: (lambda x, u: ml.ml_add(ml.diff(u, 2), ml.ml_mtimes(f, ml.ml_mpower(u, 3)))))()
    vecFun = chebop.vectorizeOp(fun)
    exactFun = (lambda f=f: (lambda x, u: ml.ml_add(ml.diff(u, 2), ml.ml_times(f, ml.ml_power(u, 3)))))()
    pass_ = ml.ml_set(pass_, ml.strcmp(ml.func2str(exactFun), ml.func2str(vecFun)), 6, 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(exactFun, x, u), ml.ml_get(vecFun, x, u))), 0), 6, 2)
    fun = (lambda b=b, c=c, g=g, h=h: (lambda x, u, v: ml.ml_vertcat(ml.ml_add(ml.ml_add(ml.diff(u, 2), ml.ml_times(b, ml.ml_power(u, 3))), ml.ml_rdivide(ml.ml_times(v, u), h)), ml.ml_add(ml.ml_add(ml.diff(v, 2), ml.ml_rdivide(ml.ml_power(v, 2), c)), ml.ml_rdivide(ml.ml_times(g, u), v)))))()
    vecFun = chebop.vectorizeOp(fun)
    exactFun = fun
    pass_ = ml.ml_set(pass_, ml.strcmp(ml.func2str(exactFun), ml.func2str(vecFun)), 7, 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(exactFun, x, u, v), ml.ml_get(vecFun, x, u, v))), 0), 7, 2)
    fun = (lambda b=b, c=c, g=g, h=h: (lambda x, u, v: ml.ml_vertcat(ml.ml_add(ml.ml_add(ml.diff(u, 2), ml.ml_mtimes(b, ml.ml_power(u, 3))), ml.ml_mrdivide(ml.ml_times(v, u), h)), ml.ml_add(ml.ml_add(ml.diff(v, 2), ml.ml_rdivide(ml.ml_power(v, 2), c)), ml.ml_rdivide(ml.ml_mtimes(g, u), v)))))()
    vecFun = chebop.vectorizeOp(fun)
    exactFun = (lambda b=b, c=c, g=g, h=h: (lambda x, u, v: ml.ml_vertcat(ml.ml_add(ml.ml_add(ml.diff(u, 2), ml.ml_times(b, ml.ml_power(u, 3))), ml.ml_rdivide(ml.ml_times(v, u), h)), ml.ml_add(ml.ml_add(ml.diff(v, 2), ml.ml_rdivide(ml.ml_power(v, 2), c)), ml.ml_rdivide(ml.ml_times(g, u), v)))))()
    pass_ = ml.ml_set(pass_, ml.strcmp(ml.func2str(exactFun), ml.func2str(vecFun)), 8, 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(exactFun, x, u, v), ml.ml_get(vecFun, x, u, v))), 0), 8, 2)
    fun = (lambda b=b, c=c, g=g, h=h: (lambda x, u, v: ml.ml_vertcat(ml.ml_add(ml.ml_add(ml.diff(u, 2), ml.ml_mtimes(b, ml.ml_mpower(u, 3))), ml.ml_mrdivide(ml.ml_mtimes(v, u), h)), ml.ml_add(ml.ml_add(ml.diff(v, 2), ml.ml_mrdivide(ml.ml_mpower(v, 2), c)), ml.ml_mrdivide(ml.ml_mtimes(g, u), v)))))()
    vecFun = chebop.vectorizeOp(fun)
    exactFun = (lambda b=b, c=c, g=g, h=h: (lambda x, u, v: ml.ml_vertcat(ml.ml_add(ml.ml_add(ml.diff(u, 2), ml.ml_times(b, ml.ml_power(u, 3))), ml.ml_rdivide(ml.ml_times(v, u), h)), ml.ml_add(ml.ml_add(ml.diff(v, 2), ml.ml_rdivide(ml.ml_power(v, 2), c)), ml.ml_rdivide(ml.ml_times(g, u), v)))))()
    pass_ = ml.ml_set(pass_, ml.strcmp(ml.func2str(exactFun), ml.func2str(vecFun)), 9, 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(exactFun, x, u, v), ml.ml_get(vecFun, x, u, v))), 0), 9, 2)
    s = ml.sin
    sVec = chebop.vectorizeOp(s)
    pass_ = ml.ml_set(pass_, ml.strcmp(ml.func2str(s), ml.func2str(sVec)), 10, 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(s, u), ml.ml_get(sVec, u))), 0), 10, 2)
    return pass_
