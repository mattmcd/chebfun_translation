"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_rdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_rdivide(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    alpha = ml.ml_add(ml.ml_neg(0.194758928283640), 0.075474485412665j)
    beta = ml.ml_sub(ml.ml_neg(0.526634844879922), 0.685484380523668j)
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        f_op = (lambda x: ml.sin(x))
        f = testclass.make(f_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_div_function_by_scalar(f, f_op, alpha, x), n, 1)
        g = ml.ml_rdivide(f, 0)
        pass_ = ml.ml_set(pass_, ml.isnan(g), n, 2)
        f_op = (lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x)))
        f = testclass.make(f_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_div_function_by_scalar(f, f_op, alpha, x), n, 3)
        g = ml.ml_rdivide(f, 0)
        pass_ = ml.ml_set(pass_, ml.isnan(g), n, 4)
        g = ml.ml_rdivide(f, ml.ml_horzcat(alpha, beta))
        g_exact = (lambda alpha=alpha, beta=beta: (lambda x: ml.ml_horzcat(ml.ml_rdivide(ml.sin(x), alpha), ml.ml_rdivide(ml.cos(x), beta))))()
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(10, ml.eps)), n, 5)
        g = ml.ml_rdivide(f, ml.ml_horzcat(alpha, 0))
        pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isnan(g)) and ml.ml_bool(ml.ml_not(ml.any(ml.isnan(ml.ml_get(ml.ml_getfield(g, 'coeffs', False), ml.ML_COLON, 1))))))) and ml.ml_bool(ml.all(ml.isnan(ml.ml_get(ml.ml_getfield(g, 'coeffs', False), ml.ML_COLON, 2))))), n, 6)
        f_op = (lambda x: ml.exp(x))
        f = testclass.make((lambda x: ml.exp(x)), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_div_scalar_by_function(alpha, f, f_op, x), n, 7)
        g_op = (lambda x: ml.exp(x))
        g = testclass.make(g_op, ml.ml_empty(), pref)
        f_op = (lambda x: ml.ml_sub(ml.exp(x), 1))
        f = testclass.make(f_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_div_function_by_function(f, f_op, g, g_op, x), n, 8)
        f_op = (lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(x, 2))))
        f = testclass.make(f_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_div_function_by_function(f, f_op, g, g_op, x), n, 9)
        f_op = (lambda x: ml.cos(ml.ml_mtimes(1e4, x)))
        f = testclass.make(f_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_div_function_by_function(f, f_op, g, g_op, x), n, 10)
        f_op = (lambda t: ml.sinh(ml.ml_mtimes(t, ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), 6)))))
        f = testclass.make(f_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_div_function_by_function(f, f_op, g, g_op, x), n, 11)
        try:
            f = testclass.make((lambda x: ml.sin(x)), ml.ml_empty(), pref)
            ml.disp(ml.ml_rdivide(f, ml.ml_vertcat(1, 2)))
            pass_ = ml.ml_set(pass_, ml.false, n, 12)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBTECH:rdivide:size'), n, 12)
        try:
            f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))), ml.ml_empty(), pref)
            ml.disp(ml.ml_rdivide(f, ml.ml_horzcat(1, 2, 3)))
            pass_ = ml.ml_set(pass_, ml.false, n, 13)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBTECH:rdivide:size'), n, 13)
        tol = ml.ml_mtimes(100, ml.eps)
        f = testclass.make((lambda x: ml.sin(x)), ml.ml_empty(), pref)
        h1 = ml.ml_rdivide(f, alpha)
        h2 = testclass.make((lambda alpha=alpha: (lambda x: ml.ml_rdivide(ml.sin(x), alpha)))(), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(h1, 'coeffs'), ml.ml_getfield(h2, 'coeffs')), ml.inf), tol), n, 14)
        g = testclass.make((lambda x: ml.exp(x)), ml.ml_empty(), pref)
        h1 = ml.ml_rdivide(f, g)
        h2 = testclass.make((lambda x: ml.ml_rdivide(ml.sin(x), ml.exp(x))), ml.ml_empty(), pref)
        maxlengthtmp = ml.max(ml.length(h1), ml.length(h2))
        h1 = ml.ml_dispatch('prolong', h1, maxlengthtmp)
        h2 = ml.ml_dispatch('prolong', h2, maxlengthtmp)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(h1, 'coeffs'), ml.ml_getfield(h2, 'coeffs')), ml.inf), tol), n, 15)
    return pass_

def test_div_function_by_scalar(f: Any = _UNSET, f_op: Any = _UNSET, alpha: Any = _UNSET, x: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    g = ml.ml_rdivide(f, alpha)
    g_exact = (lambda alpha=alpha, f_op=f_op: (lambda x: ml.ml_rdivide(ml.ml_get(f_op, x), alpha)))()
    result = ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps))))
    return result

def test_div_scalar_by_function(alpha: Any = _UNSET, f: Any = _UNSET, f_op: Any = _UNSET, x: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    g = ml.ml_rdivide(alpha, f)
    g_exact = (lambda alpha=alpha, f_op=f_op: (lambda x: ml.ml_rdivide(alpha, ml.ml_get(f_op, x))))()
    result = ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps))))
    return result

def test_div_function_by_function(f: Any = _UNSET, f_op: Any = _UNSET, g: Any = _UNSET, g_op: Any = _UNSET, x: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    h = ml.ml_rdivide(f, g)
    h_exact = (lambda f_op=f_op, g_op=g_op: (lambda x: ml.ml_rdivide(ml.ml_get(f_op, x), ml.ml_get(g_op, x))))()
    ml.norm(ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x)), ml.inf)
    result = ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x)), ml.inf), ml.ml_mtimes(1e4, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h), ml.eps))))
    return result
