"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/classicfun/test_rdivide.m via matlab-backends (NumPy)."""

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

def test_rdivide(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    singData = ml.ml_empty()
    singPref = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    singPref = pref
    singPref = ml.ml_setfield(singPref, 'blowup', ml.true)
    data = ml.ml_setfield(data, 'domain', ml.ml_horzcat(ml.ml_neg(2), 7))
    seedRNG(6178)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(ml.ml_getfield(data, 'domain')), ml.rand(1000, 1)), ml.ml_get(ml.ml_getfield(data, 'domain', False), 1))
    alpha = ml.ml_add(ml.ml_neg(0.194758928283640), 0.075474485412665j)
    beta = ml.ml_sub(ml.ml_neg(0.526634844879922), 0.685484380523668j)
    f_op = (lambda x: ml.sin(x))
    f = bndfun(f_op, data, pref)
    pass_ = ml.ml_set(pass_, test_div_function_by_scalar(f, f_op, alpha, x), 1)
    g = ml.ml_rdivide(f, 0)
    pass_ = ml.ml_set(pass_, ml.isnan(g), 2)
    f_op = (lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x)))
    f = bndfun(f_op, data, pref)
    pass_ = ml.ml_set(pass_, test_div_function_by_scalar(f, f_op, alpha, x), 3)
    g = ml.ml_rdivide(f, 0)
    pass_ = ml.ml_set(pass_, ml.isnan(g), 4)
    g = ml.ml_rdivide(f, ml.ml_horzcat(alpha, beta))
    g_exact = (lambda alpha=alpha, beta=beta: (lambda x: ml.ml_horzcat(ml.ml_rdivide(ml.sin(x), alpha), ml.ml_rdivide(ml.cos(x), beta))))()
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.get(g, 'vscale'), ml.eps)))), 5)
    g = ml.ml_rdivide(f, ml.ml_horzcat(alpha, 0))
    isn = ml.isnan(ml.feval(g, x))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isnan(g)) and ml.ml_bool(ml.ml_not(ml.any(ml.any(ml.ml_get(isn, ml.ML_COLON, 1))))))) and ml.ml_bool(ml.all(ml.ml_get(isn, ml.ML_COLON, 2)))), 6)
    f_op = (lambda x: ml.exp(x))
    f = bndfun((lambda x: ml.exp(x)), data, pref)
    pass_ = ml.ml_set(pass_, test_div_scalar_by_function(alpha, f, f_op, x), 7)
    g_op = (lambda x: ml.exp(x))
    g = bndfun(g_op, data, pref)
    f_op = (lambda x: ml.ml_sub(ml.exp(x), 1))
    f = bndfun(f_op, data, pref)
    pass_ = ml.ml_set(pass_, test_div_function_by_function(f, f_op, g, g_op, x), 8)
    f_op = (lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(x, 2))))
    f = bndfun(f_op, data, pref)
    pass_ = ml.ml_set(pass_, test_div_function_by_function(f, f_op, g, g_op, x), 9)
    f_op = (lambda x: ml.cos(ml.ml_mtimes(1e4, x)))
    f = bndfun(f_op, data, pref)
    pass_ = ml.ml_set(pass_, test_div_function_by_function(f, f_op, g, g_op, x), 10)
    f_op = (lambda t: ml.sinh(ml.ml_mtimes(t, ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), 6)))))
    f = bndfun(f_op, data, pref)
    pass_ = ml.ml_set(pass_, test_div_function_by_function(f, f_op, g, g_op, x), 11)
    f = bndfun((lambda x: ml.sin(x)), data, pref)
    h1 = ml.ml_rdivide(f, alpha)
    h2 = bndfun((lambda alpha=alpha: (lambda x: ml.ml_rdivide(ml.sin(x), alpha)))(), data, pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h1, x), ml.feval(h2, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.get(h2, 'vscale')), ml.eps)), 12)
    g = bndfun((lambda x: ml.exp(x)), data, pref)
    h1 = ml.ml_rdivide(f, g)
    h2 = bndfun((lambda x: ml.ml_rdivide(ml.sin(x), ml.exp(x))), data, pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h1, x), ml.feval(h2, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(5e3, ml.get(h2, 'vscale')), ml.eps)), 13)
    pow1 = ml.ml_neg(0.5)
    pow2 = ml.ml_neg(0.3)
    op1 = (lambda data=data, pow1=pow1: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(ml.ml_getfield(data, 'domain', False), 2)), pow1), ml.sin(x))))()
    op2 = (lambda data=data, pow2=pow2: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(ml.ml_getfield(data, 'domain', False), 2)), pow2), ml.ml_add(ml.ml_power(ml.cos(x), 2), 1))))()
    singData = data
    singData = ml.ml_setfield(singData, 'exponents', ml.ml_horzcat(0, pow1))
    f = bndfun(op1, singData, singPref)
    singData = ml.ml_setfield(singData, 'exponents', ml.ml_horzcat(0, pow2))
    g = bndfun(op2, singData, singPref)
    h = ml.ml_rdivide(f, g)
    vals_h = ml.feval(h, x)
    pow = ml.ml_sub(pow1, pow2)
    op = (lambda data=data, pow=pow: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(ml.ml_getfield(data, 'domain', False), 2)), pow), ml.ml_rdivide(ml.sin(x), ml.ml_add(ml.ml_power(ml.cos(x), 2), 1)))))()
    h_exact = ml.ml_get(op, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(vals_h, h_exact), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.norm(h_exact, ml.inf))), 14)
    data = ml.ml_setfield(data, 'domain', ml.ml_horzcat(2, ml.Inf))
    domCheck = ml.ml_horzcat(2, 1e2)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    opf = (lambda x: ml.exp(ml.ml_neg(ml.ml_power(x, 2))))
    opg = (lambda x: ml.ml_power(x, 2))
    oph = (lambda x: ml.ml_times(ml.exp(ml.ml_neg(ml.ml_power(x, 2))), ml.ml_power(x, ml.ml_neg(2))))
    f = unbndfun(opf, data)
    g = unbndfun(opg, data)
    h = ml.ml_rdivide(f, g)
    hVals = ml.feval(h, x)
    hExact = ml.ml_get(oph, x)
    err = ml.ml_sub(hVals, hExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.eps), ml.get(f, 'vscale'))), 15)
    return pass_

def test_div_function_by_scalar(f: Any = _UNSET, f_op: Any = _UNSET, alpha: Any = _UNSET, x: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    g = ml.ml_rdivide(f, alpha)
    g_exact = (lambda alpha=alpha, f_op=f_op: (lambda x: ml.ml_rdivide(ml.ml_get(f_op, x), alpha)))()
    err = ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)), ml.inf)
    tol = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.get(g, 'vscale'), ml.eps)))
    result = ml.ml_lt(err, tol)
    return result

def test_div_scalar_by_function(alpha: Any = _UNSET, f: Any = _UNSET, f_op: Any = _UNSET, x: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    g = ml.ml_rdivide(alpha, f)
    g_exact = (lambda alpha=alpha, f_op=f_op: (lambda x: ml.ml_rdivide(alpha, ml.ml_get(f_op, x))))()
    err = ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)), ml.inf)
    tol = ml.ml_mtimes(1e4, ml.max(ml.ml_mtimes(ml.get(g, 'vscale'), ml.eps)))
    result = ml.ml_lt(err, tol)
    return result

def test_div_function_by_function(f: Any = _UNSET, f_op: Any = _UNSET, g: Any = _UNSET, g_op: Any = _UNSET, x: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    h = ml.ml_rdivide(f, g)
    h_exact = (lambda f_op=f_op, g_op=g_op: (lambda x: ml.ml_rdivide(ml.ml_get(f_op, x), ml.ml_get(g_op, x))))()
    err = ml.norm(ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x)), ml.inf)
    tol = ml.ml_mtimes(1e5, ml.max(ml.ml_mtimes(ml.get(h, 'vscale'), ml.eps)))
    result = ml.ml_lt(err, tol)
    return result
