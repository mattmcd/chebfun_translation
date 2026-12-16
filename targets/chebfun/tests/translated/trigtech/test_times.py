"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_times.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_times(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    testclass = trigtech()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    alpha = ml.ml_add(ml.ml_neg(0.194758928283640), 0.075474485412665j)
    beta = ml.ml_sub(ml.ml_neg(0.526634844879922), 0.685484380523668j)
    f = testclass.make()
    g = testclass.make((lambda x: ml.sin(ml.ml_mtimes(ml.pi, x))), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isempty(ml.ml_times(f, f))) and ml.ml_bool(ml.isempty(ml.ml_times(f, g))))) and ml.ml_bool(ml.isempty(ml.ml_times(g, f)))), 1)
    f_op = (lambda x: ml.sin(ml.cos(ml.ml_mtimes(ml.pi, x))))
    f = testclass.make(f_op, ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, test_mult_function_by_scalar(f, f_op, alpha, x), ml.ml_colon(2, 3))
    f_op = (lambda x: ml.exp(ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.ml_neg(ml.cos(ml.ml_mtimes(ml.pi, x))))))
    f = testclass.make(f_op, ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, test_mult_function_by_scalar(f, f_op, alpha, x), ml.ml_colon(4, 5))
    f_op = (lambda x: ml.ml_rdivide(3, ml.ml_sub(4, ml.cos(ml.ml_mtimes(ml.pi, x)))))
    f = testclass.make(f_op, ml.ml_empty(), pref)
    g_op = (lambda alpha=alpha: (lambda x: ml.ml_mtimes(alpha, ml.ones(ml.size(x)))))()
    g = testclass.make(g_op, ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, test_mult_function_by_function(f, f_op, g, g_op, x, ml.false), 6)
    f_op = (lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x))))
    f = testclass.make(f_op, ml.ml_empty(), pref)
    g_op = (lambda alpha=alpha, beta=beta: (lambda x: ml.repmat(ml.ml_horzcat(alpha, beta), ml.size(x, 1), 1)))()
    g = testclass.make(g_op, ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, test_mult_function_by_function(f, f_op, g, g_op, x, ml.false), 7)
    f_op = (lambda x: ml.ones(ml.size(x)))
    f = testclass.make(f_op, ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, test_mult_function_by_function(f, f_op, f, f_op, x, ml.false), 8)
    f_op = (lambda x: ml.ml_sub(ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x))), 1))
    f = testclass.make(f_op, ml.ml_empty(), pref)
    g_op = (lambda x: ml.ml_rdivide(3, ml.ml_sub(4, ml.cos(ml.ml_mtimes(ml.pi, x)))))
    g = testclass.make(g_op, ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, test_mult_function_by_function(f, f_op, g, g_op, x, ml.false), 9)
    g_op = (lambda x: ml.cos(ml.ml_mtimes(ml.ml_mtimes(1e4, ml.pi), x)))
    g = testclass.make(g_op, ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, test_mult_function_by_function(f, f_op, g, g_op, x, ml.false), 10)
    g_op = (lambda x: ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(1j, 1e2), ml.pi), x)))
    g = testclass.make(g_op, ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, test_mult_function_by_function(f, f_op, g, g_op, x, ml.false), 11)
    f_op = (lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(30, ml.pi), x)), ml.ml_rdivide(3, ml.ml_sub(4, ml.cos(ml.ml_mtimes(ml.pi, x))))))
    f = testclass.make(f_op, ml.ml_empty(), pref)
    g_op = (lambda x: ml.tanh(ml.ml_add(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x)))))
    g = testclass.make(g_op, ml.ml_empty(), pref)
    h1 = ml.ml_times(f, g)
    h2 = ml.ml_times(g, f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(h1, 'coeffs'), ml.ml_getfield(h2, 'coeffs'))), ml.ml_mtimes(10, ml.eps)), 12)
    h_exact = (lambda f_op=f_op, g_op=g_op: (lambda x: ml.bsxfun(ml.ml_times, ml.ml_get(g_op, x), ml.ml_get(f_op, x))))()
    err = ml.ml_sub(ml.feval(h1, x), ml.ml_get(h_exact, x))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.abs(ml.ml_get(err, ml.ML_COLON))), ml.ml_mtimes(100, ml.eps)), 13)
    g_op = (lambda x: ml.ml_horzcat(ml.tanh(ml.ml_add(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x)))), ml.sin(ml.ml_mtimes(ml.pi, x)), ml.exp(ml.sin(ml.ml_mtimes(ml.pi, x)))))
    g = testclass.make(g_op, ml.ml_empty(), pref)
    h = ml.ml_times(f, g)
    h_exact = (lambda f_op=f_op, g_op=g_op: (lambda x: ml.ml_times(ml.ml_get(g_op, x), ml.ml_get(f_op, x))))()
    err = ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.abs(ml.ml_get(err, ml.ML_COLON))), ml.ml_mtimes(100, ml.eps)), 14)
    try:
        g = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x)))), ml.ml_empty(), pref)
        ml.disp(ml.ml_times(f, g))
        pass_ = ml.ml_set(pass_, ml.false, 15)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TRIGTECH:times:dim2'), 15)
    f_op = (lambda x: ml.ml_add(ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x))), ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(1j, 2), ml.pi), x))))
    f = testclass.make(f_op, ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, test_mult_function_by_function(f, f_op, f, f_op, x, ml.false), 16)
    g_op = (lambda x=x: (lambda t: ml.conj(ml.ml_add(ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x))), ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(1j, 2), ml.pi), x))))))()
    g = ml.conj(f)
    pass_ = ml.ml_set(pass_, test_mult_function_by_function(f, f_op, g, g_op, x, ml.true), ml.ml_colon(17, 18))
    f_op = (lambda x: ml.ml_add(1, ml.cos(ml.ml_mtimes(ml.pi, x))))
    f = testclass.make(f_op, ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, test_mult_function_by_function(f, f_op, f, f_op, x, ml.true), ml.ml_colon(19, 20))
    tol = ml.ml_mtimes(50, ml.eps)
    g_op = (lambda x: ml.ml_rdivide(3, ml.ml_sub(4, ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)))))
    g = testclass.make(g_op, ml.ml_empty(), pref)
    h1 = ml.ml_times(f, g)
    h2 = testclass.make((lambda f_op=f_op, g_op=g_op: (lambda x: ml.ml_times(ml.ml_get(f_op, x), ml.ml_get(g_op, x))))(), ml.ml_empty(), pref)
    h2 = ml.ml_dispatch('prolong', h2, ml.length(h1))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(h1, 'coeffs'), ml.ml_getfield(h2, 'coeffs')), ml.inf), tol), 21)
    # command: warning off
    ml.warning('off')
    f = testclass.make((lambda x: ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x)))))
    g = testclass.make((lambda x: x))
    h = ml.ml_times(f, g)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_not(ml.ml_getfield(g, 'ishappy'))) and ml.ml_bool(ml.ml_not(ml.ml_getfield(h, 'ishappy')))), 22)
    h = ml.ml_times(g, f)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_not(ml.ml_getfield(g, 'ishappy'))) and ml.ml_bool(ml.ml_not(ml.ml_getfield(h, 'ishappy')))), 23)
    # command: warning on
    ml.warning('on')
    return pass_

def test_mult_function_by_scalar(f: Any = _UNSET, f_op: Any = _UNSET, alpha: Any = _UNSET, x: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    g1 = ml.ml_times(f, alpha)
    g2 = ml.ml_times(alpha, f)
    result = ml.ml_set(result, ml.isequal(g1, g2), 1)
    g_exact = (lambda alpha=alpha, f_op=f_op: (lambda x: ml.ml_times(ml.ml_get(f_op, x), alpha)))()
    result = ml.ml_set(result, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g1, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(200, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g1), ml.eps)))), 2)
    return result

def test_mult_function_by_function(f: Any = _UNSET, f_op: Any = _UNSET, g: Any = _UNSET, g_op: Any = _UNSET, x: Any = _UNSET, checkpos: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    h = ml.ml_times(f, g)
    h_exact = (lambda f_op=f_op, g_op=g_op: (lambda x: ml.ml_times(ml.ml_get(f_op, x), ml.ml_get(g_op, x))))()
    result = ml.ml_set(result, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x)), ml.inf), ml.ml_mtimes(1e5, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h), ml.eps)))), 1)
    if ml.ml_bool(checkpos):
        values = h.coeffs2vals(ml.ml_getfield(h, 'coeffs'))
        result = ml.ml_set(result, ml.all(ml.ml_ge(values, 0)), 2)
    return result
