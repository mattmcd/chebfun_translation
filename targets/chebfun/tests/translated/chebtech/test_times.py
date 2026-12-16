"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_times.m via matlab-backends (NumPy)."""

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

def test_times(pref: Any = _UNSET) -> Any:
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
        f = testclass.make()
        g = testclass.make((lambda x: x), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isempty(ml.ml_times(f, f))) and ml.ml_bool(ml.isempty(ml.ml_times(f, g))))) and ml.ml_bool(ml.isempty(ml.ml_times(g, f)))), n, 1)
        f_op = (lambda x: ml.sin(x))
        f = testclass.make(f_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_mult_function_by_scalar(f, f_op, alpha, x), n, ml.ml_colon(2, 3))
        f_op = (lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x)))
        f = testclass.make(f_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_mult_function_by_scalar(f, f_op, alpha, x), n, ml.ml_colon(4, 5))
        f_op = (lambda x: ml.sin(x))
        f = testclass.make(f_op, ml.ml_empty(), pref)
        g_op = (lambda alpha=alpha: (lambda x: ml.ml_mtimes(alpha, ml.ones(ml.size(x)))))()
        g = testclass.make(g_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_mult_function_by_function(f, f_op, g, g_op, x, ml.false), n, 6)
        f_op = (lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x)))
        f = testclass.make(f_op, ml.ml_empty(), pref)
        g_op = (lambda alpha=alpha, beta=beta: (lambda x: ml.repmat(ml.ml_horzcat(alpha, beta), ml.size(x, 1), 1)))()
        g = testclass.make(g_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_mult_function_by_function(f, f_op, g, g_op, x, ml.false), n, 7)
        f_op = (lambda x: ml.ones(ml.size(x)))
        f = testclass.make(f_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_mult_function_by_function(f, f_op, f, f_op, x, ml.false), n, 8)
        f_op = (lambda x: ml.ml_sub(ml.exp(x), 1))
        f = testclass.make(f_op, ml.ml_empty(), pref)
        g_op = (lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(x, 2))))
        g = testclass.make(g_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_mult_function_by_function(f, f_op, g, g_op, x, ml.false), n, 9)
        g_op = (lambda x: ml.cos(ml.ml_mtimes(1e4, x)))
        g = testclass.make(g_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_mult_function_by_function(f, f_op, g, g_op, x, ml.false), n, 10)
        g_op = (lambda t: ml.sinh(ml.ml_mtimes(t, ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), 6)))))
        g = testclass.make(g_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_mult_function_by_function(f, f_op, g, g_op, x, ml.false), n, 11)
        f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_empty(), pref)
        g = testclass.make((lambda x: ml.tanh(x)), ml.ml_empty(), pref)
        h1 = ml.ml_times(f, g)
        h2 = ml.ml_times(g, f)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(h1, 'coeffs'), ml.ml_getfield(h2, 'coeffs'))), ml.ml_mtimes(10, ml.eps)), n, 12)
        h_exact = (lambda x: ml.ml_horzcat(ml.ml_times(ml.tanh(x), ml.sin(x)), ml.ml_times(ml.tanh(x), ml.cos(x)), ml.ml_times(ml.tanh(x), ml.exp(x))))
        err = ml.ml_sub(ml.feval(h1, x), ml.ml_get(h_exact, x))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.abs(ml.ml_get(err, ml.ML_COLON))), ml.ml_mtimes(10, ml.eps)), n, 13)
        g = testclass.make((lambda x: ml.ml_horzcat(ml.sinh(x), ml.cosh(x), ml.tanh(x))), ml.ml_empty(), pref)
        h = ml.ml_times(f, g)
        h_exact = (lambda x: ml.ml_horzcat(ml.ml_times(ml.sinh(x), ml.sin(x)), ml.ml_times(ml.cosh(x), ml.cos(x)), ml.ml_times(ml.tanh(x), ml.exp(x))))
        err = ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.abs(ml.ml_get(err, ml.ML_COLON))), ml.ml_mtimes(10, ml.eps)), n, 14)
        try:
            g = testclass.make((lambda x: ml.ml_horzcat(ml.sinh(x), ml.cosh(x))), ml.ml_empty(), pref)
            ml.disp(ml.ml_times(f, g))
            pass_ = ml.ml_set(pass_, ml.false, n, 15)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBTECH:times:dim2'), n, 15)
        f_op = (lambda t: ml.sinh(ml.ml_mtimes(t, ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), 6)))))
        f = testclass.make(f_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_mult_function_by_function(f, f_op, f, f_op, x, ml.false), n, 16)
        g_op = (lambda t: ml.conj(ml.sinh(ml.ml_mtimes(t, ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), 6))))))
        g = ml.conj(f)
        pass_ = ml.ml_set(pass_, test_mult_function_by_function(f, f_op, g, g_op, x, ml.true), n, ml.ml_colon(17, 18))
        f_op = (lambda x: ml.ml_sub(ml.exp(x), 1))
        f = testclass.make(f_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_mult_function_by_function(f, f_op, f, f_op, x, ml.true), n, ml.ml_colon(19, 20))
        tol = ml.ml_mtimes(50, ml.eps)
        g_op = (lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(x, 2))))
        g = testclass.make(g_op, ml.ml_empty(), pref)
        h1 = ml.ml_times(f, g)
        h2 = testclass.make((lambda f_op=f_op, g_op=g_op: (lambda x: ml.ml_times(ml.ml_get(f_op, x), ml.ml_get(g_op, x))))(), ml.ml_empty(), pref)
        h2 = ml.ml_dispatch('prolong', h2, ml.length(h1))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(h1, 'coeffs'), ml.ml_getfield(h2, 'coeffs')), ml.inf), tol), n, 21)
        f = testclass.make((lambda x: x))
        f8 = ml.ml_horzcat(f, f, f, f, f, f, f, f)
        f20 = ml.ml_horzcat(f8, f8, f, f, f, f)
        f8_2 = ml.ml_times(f8, f8)
        f20_2 = ml.ml_times(f20, f20)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(ml.ml_getfield(f8_2, 'coeffs', False), ml.ML_COLON, 1), ml.ml_get(ml.ml_getfield(f20_2, 'coeffs', False), ml.ML_COLON, 1)), ml.inf), tol), n, 22)
        # command: warning off
        ml.warning('off')
        f = testclass.make((lambda x: ml.cos(ml.ml_add(x, 1))))
        g = testclass.make((lambda x: ml.sqrt(ml.ml_add(x, 1))))
        h = ml.ml_times(f, g)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_not(ml.ml_getfield(g, 'ishappy'))) and ml.ml_bool(ml.ml_not(ml.ml_getfield(h, 'ishappy')))), n, 23)
        h = ml.ml_times(g, f)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_not(ml.ml_getfield(g, 'ishappy'))) and ml.ml_bool(ml.ml_not(ml.ml_getfield(h, 'ishappy')))), n, 24)
        # command: warning on
        ml.warning('on')
        xi = ml.linspace(ml.ml_neg(1), 1, 4)
        y = testclass.make((lambda x: x))
        p1 = ml.ml_power(ml.ml_times(ml.ml_times(ml.ml_sub(y, ml.ml_get(xi, 2)), ml.ml_sub(y, ml.ml_get(xi, 3))), ml.ml_sub(y, ml.ml_get(xi, 4))), 2)
        p = ml.ml_times(ml.ml_sub(y, ml.ml_get(xi, 1)), p1)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.length(p), 8)) and ml.ml_bool(ml.ml_eq(ml.length(p1), 7))), n, 25)
    return pass_

def test_mult_function_by_scalar(f: Any = _UNSET, f_op: Any = _UNSET, alpha: Any = _UNSET, x: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    g1 = ml.ml_times(f, alpha)
    g2 = ml.ml_times(alpha, f)
    result = ml.ml_set(result, ml.isequal(g1, g2), 1)
    g_exact = (lambda alpha=alpha, f_op=f_op: (lambda x: ml.ml_times(ml.ml_get(f_op, x), alpha)))()
    result = ml.ml_set(result, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g1, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g1), ml.eps)))), 2)
    return result

def test_mult_function_by_function(f: Any = _UNSET, f_op: Any = _UNSET, g: Any = _UNSET, g_op: Any = _UNSET, x: Any = _UNSET, checkpos: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    h = ml.ml_times(f, g)
    h_exact = (lambda f_op=f_op, g_op=g_op: (lambda x: ml.ml_times(ml.ml_get(f_op, x), ml.ml_get(g_op, x))))()
    tol = ml.ml_mtimes(1e4, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h), ml.eps)))
    result = ml.ml_set(result, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x)), ml.inf), tol), 1)
    if ml.ml_bool(checkpos):
        values = h.coeffs2vals(ml.ml_getfield(h, 'coeffs'))
        result = ml.ml_set(result, ml.all(ml.ml_ge(values, ml.ml_neg(tol))), 2)
    return result
