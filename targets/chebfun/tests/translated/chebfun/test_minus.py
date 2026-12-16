"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_minus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_minus(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    alpha = ml.ml_add(ml.ml_neg(0.194758928283640), 0.075474485412665j)
    f = chebfun((lambda x: ml.sin(x)), pref)
    g = chebfun()
    pass_ = ml.ml_set(pass_, ml.isempty(ml.ml_sub(f, ml.ml_empty())), 1)
    pass_ = ml.ml_set(pass_, ml.isempty(ml.ml_sub(f, g)), 2)
    pref = ml.ml_setfield(pref, 'splitting', 1)
    f1_op = (lambda x: ml.ml_times(ml.sin(x), ml.abs(ml.ml_sub(x, 0.1))))
    f1 = chebfun(f1_op, pref)
    pass_ = ml.ml_set(pass_, test_sub_function_and_scalar(f1, f1_op, alpha, x), ml.ml_colon(3, 4))
    g1_op = (lambda x: ml.ml_times(ml.cos(x), ml.sign(ml.ml_add(x, 0.2))))
    g1 = chebfun(g1_op, pref)
    pass_ = ml.ml_set(pass_, test_sub_function_and_function(f1, f1_op, g1, g1_op, x), ml.ml_colon(5, 6))
    f2_op = (lambda x: ml.ml_horzcat(ml.ml_times(ml.sin(x), ml.abs(ml.ml_sub(x, 0.1))), ml.exp(x)))
    f2 = chebfun(f2_op, pref)
    pass_ = ml.ml_set(pass_, test_sub_function_and_scalar(f2, f2_op, alpha, x), ml.ml_colon(7, 8))
    g2_op = (lambda x: ml.ml_horzcat(ml.ml_times(ml.cos(x), ml.sign(ml.ml_add(x, 0.2))), ml.tan(x)))
    g2 = chebfun(g2_op, pref)
    pass_ = ml.ml_set(pass_, test_sub_function_and_function(f2, f2_op, g2, g2_op, x), ml.ml_colon(9, 10))
    pass_ = ml.ml_set(pass_, test_sub_function_and_scalar(ml.ml_transpose(f1), (lambda f1_op=f1_op: (lambda x: ml.ml_transpose(ml.ml_get(f1_op, x))))(), alpha, x), ml.ml_colon(11, 12))
    pass_ = ml.ml_set(pass_, test_sub_function_and_function(ml.ml_transpose(f1), (lambda f1_op=f1_op: (lambda x: ml.ml_transpose(ml.ml_get(f1_op, x))))(), ml.ml_transpose(g1), (lambda g1_op=g1_op: (lambda x: ml.ml_transpose(ml.ml_get(g1_op, x))))(), x), ml.ml_colon(13, 14))
    try:
        h = ml.ml_sub(f1, ml.uint8(128))
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:plus:unknown'), 15)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.true, 15)
    try:
        h = ml.ml_sub(f1, ml.ml_transpose(g1))
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:plus:matdim'), 16)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.true, 16)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_mtimes(3, ml.pi))
    domCheck = ml.ml_horzcat(ml.ml_neg(1e6), ml.ml_mtimes(3, ml.pi))
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    opf = (lambda x: ml.ml_times(x, ml.exp(x)))
    opg = (lambda x: ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), x))
    oph = (lambda x: ml.ml_sub(ml.ml_times(x, ml.exp(x)), ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), x)))
    f = chebfun(opf, dom)
    g = chebfun(opg, dom)
    h = ml.ml_sub(f, g)
    hVals = ml.feval(h, x)
    hExact = ml.ml_get(oph, x)
    err = ml.ml_sub(hVals, hExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.eps), ml.get(h, 'vscale'))), 17)
    return pass_

def test_sub_function_and_scalar(f: Any = _UNSET, f_op: Any = _UNSET, alpha: Any = _UNSET, x: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    g1 = ml.ml_sub(f, alpha)
    g2 = ml.ml_sub(alpha, f)
    result = ml.ml_set(result, ml.isequal(g1, ml.ml_neg(g2)), 1)
    g_exact = (lambda alpha=alpha, f_op=f_op: (lambda x: ml.ml_sub(ml.ml_get(f_op, x), alpha)))()
    result = ml.ml_set(result, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g1, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(100, ml.ml_dispatch('vscale', g1)), ml.eps)), 2)
    return result

def test_sub_function_and_function(f: Any = _UNSET, f_op: Any = _UNSET, g: Any = _UNSET, g_op: Any = _UNSET, x: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    h1 = ml.ml_sub(f, g)
    h2 = ml.ml_sub(g, f)
    result = ml.ml_set(result, ml.isequal(h1, ml.ml_neg(h2)), 1)
    h_exact = (lambda f_op=f_op, g_op=g_op: (lambda x: ml.ml_sub(ml.ml_get(f_op, x), ml.ml_get(g_op, x))))()
    ml.norm(ml.ml_sub(ml.feval(h1, x), ml.ml_get(h_exact, x)), ml.inf)
    result = ml.ml_set(result, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h1, x), ml.ml_get(h_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(100, ml.ml_dispatch('vscale', h1)), ml.eps)), 2)
    return result
