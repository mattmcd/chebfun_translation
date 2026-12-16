"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_times.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
quasimatrix = LazySymbol('chebfun_target.translated.quasimatrix', 'quasimatrix')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_times(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    alpha = ml.ml_add(ml.ml_neg(0.194758928283640), 0.075474485412665j)
    f = chebfun(ml.sin, ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    pass_ = ml.ml_set(pass_, ml.isempty(ml.ml_times(f, ml.ml_empty())), 1)
    pass_ = ml.ml_set(pass_, ml.isempty(ml.ml_times(f, chebfun())), 2)
    pref = ml.ml_setfield(pref, 'splitting', 1)
    f1_op = (lambda x: ml.ml_times(ml.sin(x), ml.abs(ml.ml_sub(x, 0.1))))
    f1 = chebfun(f1_op, pref)
    pass_ = ml.ml_set(pass_, test_mult_function_by_scalar(f1, f1_op, alpha, x), ml.ml_colon(3, 4))
    g1_op = (lambda x: ml.ml_times(ml.cos(x), ml.sign(ml.ml_add(x, 0.2))))
    g1 = chebfun(g1_op, pref)
    pass_ = ml.ml_set(pass_, test_mult_function_by_function(f1, f1_op, g1, g1_op, x), ml.ml_colon(5, 6))
    f2_op = (lambda x: ml.ml_horzcat(ml.ml_times(ml.sin(x), ml.abs(ml.ml_sub(x, 0.1))), ml.exp(x)))
    f2 = chebfun(f2_op, pref)
    pass_ = ml.ml_set(pass_, test_mult_function_by_scalar(f2, f2_op, alpha, x), ml.ml_colon(7, 8))
    g2_op = (lambda x: ml.ml_horzcat(ml.ml_times(ml.cos(x), ml.sign(ml.ml_add(x, 0.2))), ml.tan(x)))
    g2 = chebfun(g2_op, pref)
    pass_ = ml.ml_set(pass_, test_mult_function_by_function(f2, f2_op, g2, g2_op, x), ml.ml_colon(9, 10))
    pass_ = ml.ml_set(pass_, test_mult_function_by_scalar(ml.ml_transpose(f1), (lambda f1_op=f1_op: (lambda x: ml.ml_transpose(ml.ml_get(f1_op, x))))(), alpha, x), ml.ml_colon(11, 12))
    pass_ = ml.ml_set(pass_, test_mult_function_by_function(ml.ml_transpose(f1), (lambda f1_op=f1_op: (lambda x: ml.ml_transpose(ml.ml_get(f1_op, x))))(), ml.ml_transpose(g1), (lambda g1_op=g1_op: (lambda x: ml.ml_transpose(ml.ml_get(g1_op, x))))(), x), ml.ml_colon(13, 14))
    f2q = quasimatrix(f2_op, pref)
    pass_ = ml.ml_set(pass_, test_mult_function_by_scalar(f2q, f2_op, alpha, x), ml.ml_colon(15, 16))
    pass_ = ml.ml_set(pass_, test_mult_function_by_function(f2q, f2_op, g2, g2_op, x), ml.ml_colon(17, 18))
    g2q = quasimatrix(g2_op, pref)
    pass_ = ml.ml_set(pass_, test_mult_function_by_function(f2q, f2_op, g2q, g2_op, x), ml.ml_colon(19, 20))
    try:
        h = ml.ml_times(f1, 'X')
        pass_ = ml.ml_set(pass_, ml.false, 21)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:times:unknown'), 21)
    try:
        h = ml.ml_times(f1, ml.ml_transpose(f1))
        pass_ = ml.ml_set(pass_, ml.false, 22)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:times:matdim'), 22)
    try:
        h = ml.ml_times(f1, ml.ml_transpose(g2q))
        pass_ = ml.ml_set(pass_, ml.false, 23)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:times:matdim'), 23)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    seedRNG(6178)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(dom), ml.rand(100, 1)), ml.ml_get(dom, 1))
    c = 3
    pow = ml.ml_neg(0.5)
    op = (lambda dom=dom, pow=pow: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 2)), pow), ml.sin(x))))()
    op_exact = (lambda c=c, dom=dom, pow=pow: (lambda x: ml.ml_times(ml.ml_mtimes(c, ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 2)), pow)), ml.sin(x))))()
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(0, pow), 'splitting', 'on')
    g = ml.ml_times(c, f)
    g_exact = chebfun(op_exact, dom, 'exps', ml.ml_horzcat(0, pow), 'splitting', 'on')
    err = ml.norm(ml.ml_sub(ml.feval(g, x), ml.feval(g_exact, x)), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(50, ml.eps), ml.norm(ml.feval(g_exact, x), ml.inf))), 24)
    pow1 = ml.ml_neg(0.3)
    pow2 = ml.ml_neg(0.5)
    op1 = (lambda dom=dom, pow1=pow1: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 2)), pow1), ml.sin(ml.ml_mtimes(100, x)))))()
    op2 = (lambda dom=dom, pow2=pow2: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 2)), pow2), ml.cos(ml.ml_mtimes(300, x)))))()
    op_exact = (lambda dom=dom, pow1=pow1, pow2=pow2: (lambda x: ml.ml_times(ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 2)), ml.ml_add(pow1, pow2)), ml.sin(ml.ml_mtimes(100, x))), ml.cos(ml.ml_mtimes(300, x)))))()
    f = chebfun(op1, dom, 'exps', ml.ml_horzcat(0, pow1), 'splitting', 'on')
    g = chebfun(op2, dom, 'exps', ml.ml_horzcat(0, pow2), 'splitting', 'on')
    h = ml.ml_times(f, g)
    h_exact = chebfun(op_exact, dom, 'exps', ml.ml_horzcat(0, ml.ml_add(pow1, pow2)), 'splitting', 'on')
    err = ml.norm(ml.ml_sub(ml.feval(h, x), ml.feval(h_exact, x)), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(1e4, ml.eps), ml.norm(ml.feval(h_exact, x), ml.inf))), 25)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.Inf)
    domCheck = ml.ml_horzcat(ml.ml_neg(1e2), 1e2)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    opf = (lambda x: ml.ml_times(ml.ml_power(x, 2), ml.exp(ml.ml_neg(ml.ml_power(x, 2)))))
    opg = (lambda x: ml.ml_rdivide(ml.ml_sub(1, ml.exp(ml.ml_neg(ml.ml_power(x, 2)))), x))
    oph = (lambda x: ml.ml_times(ml.ml_times(x, ml.exp(ml.ml_neg(ml.ml_power(x, 2)))), ml.ml_sub(1, ml.exp(ml.ml_neg(ml.ml_power(x, 2))))))
    f = chebfun(opf, dom)
    g = chebfun(opg, dom)
    h = ml.ml_times(f, g)
    hVals = ml.feval(h, x)
    hExact = ml.ml_get(oph, x)
    err = ml.ml_sub(hVals, hExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.get(f, 'vscale'))), 26)
    dom = ml.ml_horzcat(0, ml.pi, ml.ml_mtimes(2, ml.pi))
    f = chebfun((lambda x: ml.ml_power(x, 2)), dom, pref)
    g = chebfun((lambda x: ml.cos(x)), ml.ml_horzcat(ml.ml_get(dom, 1), ml.ml_get(dom, ml.ml_end(dom, 0, 1))), 'periodic')
    h1 = ml.ml_times(f, g)
    pass_ = ml.ml_set(pass_, ml.strcmpi(ml.func2str(ml.get(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(h1, 'funs', False), 1), 'onefun'), 'tech')), ml.func2str(ml.get(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 'onefun'), 'tech'))), 27)
    h2 = chebfun((lambda x: ml.ml_times(ml.ml_power(x, 2), ml.cos(x))), dom, pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h1, h2), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.eps), ml.get(h2, 'vscale'))), 28)
    f = chebfun((lambda x: ml.ml_horzcat(ml.cos(x), ml.sin(x))), ml.ml_horzcat(ml.ml_get(dom, 1), ml.ml_get(dom, ml.ml_end(dom, 0, 1))), 'periodic')
    g = chebfun((lambda x: ml.ml_horzcat(x, ml.ml_power(x, 3))), dom, pref)
    h1 = ml.ml_times(f, g)
    pass_ = ml.ml_set(pass_, ml.strcmpi(ml.func2str(ml.get(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(ml.ml_get(h1, ml.ML_COLON, 1), 'funs', False), 1), 'onefun'), 'tech')), ml.func2str(ml.get(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(ml.ml_get(g, ml.ML_COLON, 1), 'funs', False), 1), 'onefun'), 'tech'))), 29)
    pass_ = ml.ml_set(pass_, ml.strcmpi(ml.func2str(ml.get(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(ml.ml_get(h1, ml.ML_COLON, 2), 'funs', False), 1), 'onefun'), 'tech')), ml.func2str(ml.get(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(ml.ml_get(g, ml.ML_COLON, 2), 'funs', False), 1), 'onefun'), 'tech'))), 30)
    h2 = chebfun((lambda x: ml.ml_horzcat(ml.ml_times(x, ml.cos(x)), ml.ml_times(ml.ml_power(x, 3), ml.sin(x)))), dom, pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h1, h2), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.get(h2, 'vscale'))), 31)
    return pass_

def test_mult_function_by_scalar(f: Any = _UNSET, f_op: Any = _UNSET, alpha: Any = _UNSET, x: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    g1 = ml.ml_times(f, alpha)
    g2 = ml.ml_times(alpha, f)
    result = ml.ml_set(result, ml.isequal(g1, g2), 1)
    g_exact = (lambda alpha=alpha, f_op=f_op: (lambda x: ml.ml_times(ml.ml_get(f_op, x), alpha)))()
    err = ml.ml_sub(ml.feval(g1, x), ml.ml_get(g_exact, x))
    result = ml.ml_set(result, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g1), ml.eps)))), 2)
    return result

def test_mult_function_by_function(f: Any = _UNSET, f_op: Any = _UNSET, g: Any = _UNSET, g_op: Any = _UNSET, x: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    h1 = ml.ml_times(f, g)
    h2 = ml.ml_times(g, f)
    result = ml.ml_set(result, ml.ml_lt(ml.norm(ml.ml_sub(h1, h2)), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h1), ml.eps)))), 1)
    h_exact = (lambda f_op=f_op, g_op=g_op: (lambda x: ml.ml_times(ml.ml_get(f_op, x), ml.ml_get(g_op, x))))()
    err = ml.ml_sub(ml.feval(h1, x), ml.ml_get(h_exact, x))
    result = ml.ml_set(result, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h1), ml.eps)))), 2)
    return result
