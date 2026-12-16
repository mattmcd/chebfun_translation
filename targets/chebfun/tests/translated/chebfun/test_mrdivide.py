"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_mrdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpoly = LazySymbol('chebfun_target.translated.chebpoly', 'chebpoly')
legpoly = LazySymbol('chebfun_target.translated.legpoly', 'legpoly')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_mrdivide(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    C = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(6178)
    xr = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    T = ml.ml_dispatch('restrict', chebpoly(ml.ml_colon(0, 3)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1))
    L = ml.ml_dispatch('restrict', legpoly(ml.ml_colon(0, 3)), ml.ml_horzcat(ml.ml_neg(1), 0, 1))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(ml.ml_mrdivide(T, 2), ml.ml_mtimes(0.5, T))), ml.ml_mtimes(10, ml.eps)), 1)
    B = T
    A = ml.ml_colon(1, 4)
    x = ml.ml_mrdivide(A, B, 'ls')
    x0 = ml.feval(x, 0)
    x0_true = ml.ml_neg(2.625)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(x0, x0_true)), ml.ml_mtimes(100, ml.eps)), 2)
    A = ml.eye(4)
    X = ml.ml_mrdivide(A, L, 'ls')
    X0 = ml.feval(X, 0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(X0, ml.ml_transpose(ml.ml_horzcat(0.5, 0, ml.ml_neg(1.25), 0)))), ml.ml_mtimes(1e2, ml.eps)), 3)
    A = T
    B = ml.ml_colon(1, 4)
    x = ml.ml_mrdivide(A, B, 'ls')
    x0 = ml.feval(x, 0)
    x0_true = ml.ml_mrdivide(ml.ml_neg(1), 15)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(x0, x0_true)), ml.ml_mtimes(10, ml.eps)), 4)
    X = ml.ml_mrdivide(ml.ml_transpose(T), ml.ml_transpose(L), 'ls')
    C = ml.diag(ml.ml_horzcat(1, 1, ml.ml_mrdivide(4, 3), ml.ml_mrdivide(8, 5)))
    C = ml.ml_set(C, ml.ml_mrdivide(ml.ml_neg(1), 3), 3, 1)
    C = ml.ml_set(C, ml.ml_mrdivide(ml.ml_neg(3), 5), 4, 2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(X, C), ml.inf), ml.ml_mtimes(1e2, ml.eps)), 5)
    f = chebfun((lambda x: ml.ml_rdivide(ml.sin(ml.ml_mtimes(20, x)), ml.ml_add(x, 1))), 'exps', ml.ml_horzcat(ml.ml_neg(1), 0), 'splitting', 'on')
    g = ml.ml_mrdivide(f, 3)
    op = (lambda x: ml.ml_rdivide(ml.sin(ml.ml_mtimes(20, x)), ml.ml_mtimes(3, ml.ml_add(x, 1))))
    g_vals = ml.feval(g, xr)
    g_exact = ml.ml_get(op, xr)
    err = ml.ml_sub(g_vals, g_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e5, ml.ml_dispatch('vscale', g)), ml.eps)), 6)
    f = chebfun((lambda x: ml.ml_rdivide(ml.ml_add(ml.ml_power(ml.sin(ml.ml_mtimes(100, x)), 2), 1), ml.ml_power(ml.ml_sub(1, x), 0.4))), 'exps', ml.ml_horzcat(0, ml.ml_neg(0.4)), 'splitting', 'on')
    g = ml.ml_mrdivide(5, f, 'ls')
    err = ml.abs(ml.ml_sub(ml.ml_mtimes(g, f), 5))
    tol = ml.ml_mtimes(ml.ml_mtimes(100, ml.ml_dispatch('vscale', g)), ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(err), tol), 7)
    f = chebfun((lambda x: ml.ml_rdivide(ml.ml_add(ml.ml_power(ml.sin(ml.ml_mtimes(30, x)), 2), 1), ml.ml_power(ml.ml_sub(1, x), 0.3))), 'exps', ml.ml_horzcat(0, ml.ml_neg(0.3)), 'splitting', 'on')
    f = ml.ml_transpose(f)
    g = chebfun((lambda x: ml.ml_rdivide(ml.ml_mtimes(9, ml.ml_add(ml.ml_power(ml.sin(ml.ml_mtimes(30, x)), 2), 1)), ml.ml_power(ml.ml_sub(1, x), 0.3))), 'exps', ml.ml_horzcat(0, ml.ml_neg(0.3)), 'splitting', 'on')
    g = ml.ml_transpose(g)
    h = ml.ml_mrdivide(g, f, 'ls')
    err = ml.ml_sub(h, 9)
    tol = ml.ml_mtimes(ml.ml_mtimes(100, ml.ml_dispatch('vscale', f)), ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(err), tol), 8)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_mtimes(3, ml.pi))
    domCheck = ml.ml_horzcat(ml.ml_neg(1e6), ml.ml_mtimes(3, ml.pi))
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    op = (lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_times(x, ml.exp(x)), ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), x)))
    A = chebfun(op, dom)
    B = 3
    X = ml.ml_mrdivide(A, B, 'ls')
    opExact = (lambda x: ml.ml_horzcat(ml.ml_mrdivide(ml.exp(x), 3), ml.ml_mrdivide(ml.ml_times(x, ml.exp(x)), 3), ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), ml.ml_mtimes(3, x))))
    XVals = ml.feval(X, x)
    XExact = ml.ml_get(opExact, x)
    err = ml.ml_sub(XVals, XExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.eps, ml.get(X, 'vscale'))))), 9)
    try:
        f = chebfun((lambda x: ml.exp(x)))
        g = 0
        ml.ml_mrdivide(f, g)
        pass_ = ml.ml_set(pass_, ml.false, 10)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strfind(ml.ml_getfield(ME, 'identifier'), 'divisionByZero'), 10)
    return pass_
