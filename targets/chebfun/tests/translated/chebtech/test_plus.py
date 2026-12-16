"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_plus.m via matlab-backends (NumPy)."""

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

def test_plus(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    alpha = ml.ml_add(ml.ml_neg(0.194758928283640), 0.075474485412665j)
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        f = testclass.make()
        g = testclass.make((lambda x: x), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isempty(ml.ml_add(f, f))) and ml.ml_bool(ml.isempty(ml.ml_add(f, g))))) and ml.ml_bool(ml.isempty(ml.ml_add(g, f)))), n, 1)
        f_op = (lambda x: ml.sin(x))
        f = testclass.make(f_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_add_function_to_scalar(f, f_op, alpha, x), n, ml.ml_colon(2, 3))
        f_op = (lambda x: ml.zeros(ml.size(x)))
        f = testclass.make(f_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_add_function_to_function(f, f_op, f, f_op, x), n, ml.ml_colon(4, 5))
        f_op = (lambda x: ml.ml_sub(ml.exp(x), 1))
        f = testclass.make(f_op, ml.ml_empty(), pref)
        g_op = (lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(x, 2))))
        g = testclass.make(g_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_add_function_to_function(f, f_op, g, g_op, x), n, ml.ml_colon(6, 7))
        g_op = (lambda x: ml.cos(ml.ml_mtimes(1e4, x)))
        g = testclass.make(g_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_add_function_to_function(f, f_op, g, g_op, x), n, ml.ml_colon(8, 9))
        g_op = (lambda t: ml.sinh(ml.ml_mtimes(t, ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), 6)))))
        g = testclass.make(g_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_add_function_to_function(f, f_op, g, g_op, x), n, ml.ml_colon(10, 11))
        f_op = (lambda x: ml.ml_horzcat(ml.zeros(ml.size(x)), ml.zeros(ml.size(x)), ml.zeros(ml.size(x))))
        f = testclass.make(f_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_add_function_to_function(f, f_op, f, f_op, x), n, ml.ml_colon(12, 13))
        f_op = (lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x)))
        f = testclass.make(f_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_add_function_to_scalar(f, f_op, alpha, x), n, ml.ml_colon(14, 15))
        g_op = (lambda x: ml.ml_horzcat(ml.cosh(x), ml.airy(ml.ml_mtimes(1j, x)), ml.sinh(x)))
        g = testclass.make(g_op, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_add_function_to_function(f, f_op, g, g_op, x), n, ml.ml_colon(16, 17))
        g_op = (lambda x: ml.sin(x))
        g = testclass.make(g_op, ml.ml_empty(), pref)
        try:
            h = ml.ml_add(f, g)
            pass_ = ml.ml_set(pass_, ml.false, n, 18)
            if ml.ml_bool(ml.verLessThan('matlab', '9.1')):
                pass_ = ml.ml_set(pass_, ml.false, n, 18)
            else:
                pass_ = ml.ml_set(pass_, ml.true, n, 18)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            if ml.ml_bool(ml.verLessThan('matlab', '9.1')):
                pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'MATLAB:dimagree'), n, 18)
            else:
                pass_ = ml.ml_set(pass_, ml.false, n, 18)
        tol = ml.ml_mtimes(10, ml.eps)
        f = testclass.make((lambda x: x), ml.ml_empty(), pref)
        g = testclass.make((lambda x: ml.ml_sub(ml.cos(x), 1)), ml.ml_empty(), pref)
        h1 = ml.ml_add(f, g)
        h2 = testclass.make((lambda x: ml.ml_sub(ml.ml_add(x, ml.cos(x)), 1)), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(h1, 'coeffs'), ml.ml_getfield(h2, 'coeffs')), ml.inf), tol), n, 19)
        f = testclass.make((lambda x: ml.cos(ml.ml_add(x, 1))))
        g = testclass.make((lambda x: ml.sqrt(ml.ml_add(x, 1))))
        h = ml.ml_add(f, g)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_not(ml.ml_getfield(g, 'ishappy'))) and ml.ml_bool(ml.ml_not(ml.ml_getfield(h, 'ishappy')))), n, 20)
        h = ml.ml_add(g, f)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_not(ml.ml_getfield(g, 'ishappy'))) and ml.ml_bool(ml.ml_not(ml.ml_getfield(h, 'ishappy')))), n, 21)
        f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))))
        g = ml.ml_add(f, ml.ml_horzcat(1, 2, 3))
        g_exact = (lambda x: ml.ml_horzcat(ml.ml_add(1, ml.sin(x)), ml.ml_add(2, ml.cos(x)), ml.ml_add(3, ml.exp(x))))
        err = ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))), n, 22)
        f = testclass.make((lambda x: ml.sin(x)))
        g = ml.ml_add(f, ml.ml_horzcat(1, 2, 3))
        g_exact = (lambda x: ml.ml_horzcat(ml.ml_add(1, ml.sin(x)), ml.ml_add(2, ml.sin(x)), ml.ml_add(3, ml.sin(x))))
        err = ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x))
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isequal(ml.size(ml.ml_getfield(g, 'coeffs'), 2), 3)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))))), n, 23)
    return pass_

def test_add_function_to_scalar(f: Any = _UNSET, f_op: Any = _UNSET, alpha: Any = _UNSET, x: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    g1 = ml.ml_add(f, alpha)
    g2 = ml.ml_add(alpha, f)
    result = ml.ml_set(result, ml.isequal(g1, g2), 1)
    g_exact = (lambda alpha=alpha, f_op=f_op: (lambda x: ml.ml_add(ml.ml_get(f_op, x), alpha)))()
    result = ml.ml_set(result, ml.ml_le(ml.norm(ml.ml_sub(ml.feval(g1, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g1), ml.eps)))), 2)
    return result

def test_add_function_to_function(f: Any = _UNSET, f_op: Any = _UNSET, g: Any = _UNSET, g_op: Any = _UNSET, x: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    h1 = ml.ml_add(f, g)
    h2 = ml.ml_add(g, f)
    result = ml.ml_set(result, ml.isequal(h1, h2), 1)
    h_exact = (lambda f_op=f_op, g_op=g_op: (lambda x: ml.ml_add(ml.ml_get(f_op, x), ml.ml_get(g_op, x))))()
    ml.norm(ml.ml_sub(ml.feval(h1, x), ml.ml_get(h_exact, x)), ml.inf)
    result = ml.ml_set(result, ml.ml_le(ml.norm(ml.ml_sub(ml.feval(h1, x), ml.ml_get(h_exact, x)), ml.inf), ml.ml_mtimes(1e4, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h1), ml.eps)))), 2)
    return result
