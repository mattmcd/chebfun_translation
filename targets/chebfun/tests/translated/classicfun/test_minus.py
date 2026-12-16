"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/classicfun/test_minus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')
unbndfun = LazySymbol('chebfun_target.translated.unbndfun._class', 'unbndfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_minus(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    data = ml.ml_setfield(data, 'domain', ml.ml_horzcat(ml.ml_neg(2), 7))
    seedRNG(6178)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(ml.ml_getfield(data, 'domain')), ml.rand(100, 1)), ml.ml_get(ml.ml_getfield(data, 'domain', False), 1))
    alpha = ml.ml_add(ml.randn(), ml.ml_mtimes(1j, ml.randn()))
    f = bndfun()
    g = bndfun((lambda x: x), data, pref)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isempty(ml.ml_sub(f, f))) and ml.ml_bool(ml.isempty(ml.ml_sub(f, g))))) and ml.ml_bool(ml.isempty(ml.ml_sub(g, f)))), 1)
    f_op = (lambda x: ml.sin(x))
    f = bndfun(f_op, data, pref)
    pass_ = ml.ml_set(pass_, test_sub_function_and_scalar(f, f_op, alpha, x), ml.ml_colon(2, 3))
    f_op = (lambda x: ml.zeros(ml.size(x)))
    f = bndfun(f_op, data, pref)
    pass_ = ml.ml_set(pass_, test_sub_function_and_function(f, f_op, f, f_op, x), ml.ml_colon(4, 5))
    f_op = (lambda x: ml.ml_sub(ml.exp(x), 1))
    f = bndfun(f_op, data, pref)
    g_op = (lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(x, 2))))
    g = bndfun(g_op, data, pref)
    pass_ = ml.ml_set(pass_, test_sub_function_and_function(f, f_op, g, g_op, x), ml.ml_colon(6, 7))
    g_op = (lambda x: ml.cos(ml.ml_mtimes(1e4, x)))
    g = bndfun(g_op, data, pref)
    pass_ = ml.ml_set(pass_, test_sub_function_and_function(f, f_op, g, g_op, x), ml.ml_colon(8, 9))
    g_op = (lambda t: ml.sinh(ml.ml_mtimes(t, ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), 6)))))
    g = bndfun(g_op, data, pref)
    pass_ = ml.ml_set(pass_, test_sub_function_and_function(f, f_op, g, g_op, x), ml.ml_colon(10, 11))
    f_op = (lambda x: ml.ml_horzcat(ml.zeros(ml.size(x)), ml.zeros(ml.size(x)), ml.zeros(ml.size(x))))
    f = bndfun(f_op, data, pref)
    pass_ = ml.ml_set(pass_, test_sub_function_and_function(f, f_op, f, f_op, x), ml.ml_colon(12, 13))
    f_op = (lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x)))
    f = bndfun(f_op, data, pref)
    pass_ = ml.ml_set(pass_, test_sub_function_and_scalar(f, f_op, alpha, x), ml.ml_colon(14, 15))
    g_op = (lambda x: ml.ml_horzcat(ml.cosh(x), ml.airy(ml.ml_mtimes(1j, x)), ml.sinh(x)))
    g = bndfun(g_op, data, pref)
    pass_ = ml.ml_set(pass_, test_sub_function_and_function(f, f_op, g, g_op, x), ml.ml_colon(16, 17))
    g_op = (lambda x: ml.sin(x))
    g = bndfun(g_op, data, pref)
    try:
        h = ml.ml_sub(f, g)
        if ml.ml_bool(ml.verLessThan('matlab', '9.1')):
            pass_ = ml.ml_set(pass_, ml.false, 18)
        else:
            pass_ = ml.ml_set(pass_, ml.true, 18)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        if ml.ml_bool(ml.verLessThan('matlab', '9.1')):
            pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'message'), 'Matrix dimensions must agree.'), 18)
        else:
            pass_ = ml.ml_set(pass_, ml.false, 18)
    f = bndfun((lambda x: x), data, pref)
    g = bndfun((lambda x: ml.ml_sub(ml.cos(x), 1)), data, pref)
    h1 = ml.ml_sub(f, g)
    h1_vals = ml.feval(h1, x)
    h2 = bndfun((lambda x: ml.ml_sub(x, ml.ml_sub(ml.cos(x), 1))), data, pref)
    h2_vals = ml.feval(h2, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h1_vals, h2_vals), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.eps), ml.get(h1, 'vscale'))), 19)
    f = bndfun((lambda x: ml.cos(ml.ml_add(x, 1))), data)
    g = bndfun((lambda x: ml.sqrt(ml.ml_add(x, 1))), data)
    h = ml.ml_sub(f, g)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_not(ml.get(g, 'ishappy'))) and ml.ml_bool(ml.ml_not(ml.get(h, 'ishappy')))), 20)
    h = ml.ml_sub(g, f)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_not(ml.get(g, 'ishappy'))) and ml.ml_bool(ml.ml_not(ml.get(h, 'ishappy')))), 21)
    data = ml.ml_setfield(data, 'domain', ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_mtimes(3, ml.pi)))
    domCheck = ml.ml_horzcat(ml.ml_neg(1e6), ml.ml_mtimes(3, ml.pi))
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    opf = (lambda x: ml.ml_times(x, ml.exp(x)))
    opg = (lambda x: ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), x))
    oph = (lambda x: ml.ml_sub(ml.ml_times(x, ml.exp(x)), ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), x)))
    f = unbndfun(opf, data)
    g = unbndfun(opg, data)
    h = ml.ml_sub(f, g)
    hVals = ml.feval(h, x)
    hExact = ml.ml_get(oph, x)
    err = ml.ml_sub(hVals, hExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.eps), ml.get(h, 'vscale'))), 22)
    return pass_

def test_sub_function_and_scalar(f: Any = _UNSET, f_op: Any = _UNSET, alpha: Any = _UNSET, x: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    g1 = ml.ml_sub(f, alpha)
    g2 = ml.ml_sub(alpha, f)
    result = ml.ml_set(result, ml.isequal(g1, ml.ml_neg(g2)), 1)
    g_exact = (lambda alpha=alpha, f_op=f_op: (lambda x: ml.ml_sub(ml.ml_get(f_op, x), alpha)))()
    result = ml.ml_set(result, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g1, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.get(f, 'vscale'), ml.eps)))), 2)
    return result

def test_sub_function_and_function(f: Any = _UNSET, f_op: Any = _UNSET, g: Any = _UNSET, g_op: Any = _UNSET, x: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    h1 = ml.ml_sub(f, g)
    h2 = ml.ml_sub(g, f)
    result = ml.ml_set(result, ml.isequal(h1, ml.ml_neg(h2)), 1)
    h_exact = (lambda f_op=f_op, g_op=g_op: (lambda x: ml.ml_sub(ml.ml_get(f_op, x), ml.ml_get(g_op, x))))()
    ml.norm(ml.ml_sub(ml.feval(h1, x), ml.ml_get(h_exact, x)), ml.inf)
    result = ml.ml_set(result, ml.ml_le(ml.norm(ml.ml_sub(ml.feval(h1, x), ml.ml_get(h_exact, x)), ml.inf), ml.ml_mtimes(100, ml.max(ml.ml_mtimes(ml.get(h1, 'vscale'), ml.eps)))), 2)
    return result
