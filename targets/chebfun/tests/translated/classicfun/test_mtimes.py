"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/classicfun/test_mtimes.m via matlab-backends (NumPy)."""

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

def test_mtimes(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    data = ml.ml_setfield(data, 'domain', ml.ml_horzcat(ml.ml_neg(2), 7))
    seedRNG(6178)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(ml.ml_getfield(data, 'domain')), ml.rand(1000, 1)), ml.ml_get(ml.ml_getfield(data, 'domain', False), 1))
    alpha = ml.ml_add(ml.randn(), ml.ml_mtimes(1j, ml.randn()))
    f = bndfun((lambda x: ml.sin(x)), data, pref)
    g = bndfun()
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isempty(ml.ml_mtimes(f, ml.ml_empty()))) and ml.ml_bool(ml.isempty(ml.ml_mtimes(ml.ml_empty(), f))))) and ml.ml_bool(ml.isempty(ml.ml_mtimes(2, g))))) and ml.ml_bool(ml.isempty(ml.ml_mtimes(g, 2)))), 1)
    f = bndfun((lambda x: ml.sin(x)), data, pref)
    g1 = ml.ml_mtimes(alpha, f)
    g2 = ml.ml_mtimes(f, alpha)
    pass_ = ml.ml_set(pass_, ml.isequal(g1, g2), 2)
    g_exact = (lambda alpha=alpha: (lambda x: ml.ml_mtimes(alpha, ml.sin(x))))()
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g1, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.get(g1, 'vscale')), ml.eps)), 3)
    g = ml.ml_mtimes(0, f)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.feval(g, x), 0)), 4)
    f = bndfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), data, pref)
    g1 = ml.ml_mtimes(alpha, f)
    g2 = ml.ml_mtimes(f, alpha)
    pass_ = ml.ml_set(pass_, ml.isequal(g1, g2), 5)
    g_exact = (lambda alpha=alpha: (lambda x: ml.ml_mtimes(alpha, ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x)))))()
    err = ml.abs(ml.ml_sub(ml.feval(g1, x), ml.ml_get(g_exact, x)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.ml_get(err, ml.ML_COLON)), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.get(g1, 'vscale'), ml.eps)))), 6)
    g = ml.ml_mtimes(0, f)
    pass_ = ml.ml_set(pass_, ml.all(ml.all(ml.ml_eq(ml.feval(g, x), ml.zeros(ml.numel(x), 3)))), 7)
    A = ml.randn(3, 3)
    g = ml.ml_mtimes(f, A)
    g_exact = (lambda A=A: (lambda x: ml.ml_mtimes(ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x)), A)))()
    err = ml.abs(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.ml_get(err, ml.ML_COLON)), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.get(g, 'vscale'), ml.eps)))), 8)
    try:
        f = bndfun((lambda x: ml.exp(x)), data)
        ml.disp(ml.ml_mtimes(ml.ml_horzcat(1, 2, 3), f))
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CLASSICFUN:mtimes:size')) and ml.ml_bool(ml.strcmp(ml.ml_getfield(ME, 'message'), 'Inner matrix dimensions must agree.'))), 9)
    try:
        f = bndfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))), data)
        ml.disp(ml.ml_mtimes(f, ml.ml_vertcat(1, 2, 3)))
        pass_ = ml.ml_set(pass_, ml.false, 10)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBTECH:mtimes:size2')) and ml.ml_bool(ml.strcmp(ml.ml_getfield(ME, 'message'), 'Inner matrix dimensions must agree.'))), 10)
    try:
        g = bndfun((lambda x: x), data)
        ml.disp(ml.ml_mtimes(f, g))
        pass_ = ml.ml_set(pass_, ml.false, 11)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'message'), 'Use .* to multiply CLASSICFUN objects.'), 11)
    try:
        ml.disp(ml.ml_mtimes(f, ml.uint8(128)))
        pass_ = ml.ml_set(pass_, ml.false, 12)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'message'), 'mtimes does not know how to multiply a CLASSICFUN and a uint8.'), 12)
    data = ml.ml_setfield(data, 'domain', ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_mtimes(ml.ml_neg(3), ml.pi)))
    domCheck = ml.ml_horzcat(ml.ml_neg(1e6), ml.ml_mtimes(ml.ml_neg(3), ml.pi))
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    op = (lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_times(x, ml.exp(x)), ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), x)))
    f = unbndfun(op, data)
    g = ml.ml_mtimes(f, A)
    gVals = ml.feval(g, x)
    op = (lambda A=A: (lambda x: ml.ml_mtimes(ml.ml_horzcat(ml.exp(x), ml.ml_times(x, ml.exp(x)), ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), x)), A)))()
    gExact = ml.ml_get(op, x)
    err = ml.ml_sub(gVals, gExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.eps, ml.get(g, 'vscale'))))), 13)
    return pass_
