"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_mldivide.m via matlab-backends (NumPy)."""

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

def test_mldivide(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    C = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(6178)
    xr = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    T = ml.ml_dispatch('restrict', chebpoly(ml.ml_colon(0, 3)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1))
    L = ml.ml_dispatch('restrict', legpoly(ml.ml_colon(0, 3)), ml.ml_horzcat(ml.ml_neg(1), 0, 1))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(ml.ml_mldivide(2, T), ml.ml_mtimes(0.5, T))), ml.ml_mtimes(10, ml.eps)), 1)
    B = ml.ml_transpose(T)
    A = ml.ml_transpose(ml.ml_colon(1, 4))
    x = ml.ml_mldivide(A, B)
    x0 = ml.feval(x, 0)
    x0_true = ml.ml_mrdivide(ml.ml_neg(1), 15)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(x0, x0_true)), ml.ml_mtimes(10, ml.eps)), 2)
    A = ml.eye(4)
    X = ml.ml_mldivide(A, B)
    X0 = ml.feval(X, 0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(X0, ml.ml_transpose(ml.ml_horzcat(1, 0, ml.ml_neg(1), 0)))), ml.ml_mtimes(10, ml.eps)), 3)
    A = ml.ml_transpose(T)
    B = ml.ml_transpose(ml.ml_colon(1, 4))
    X = ml.ml_mldivide(A, B)
    X0 = ml.feval(X, 0)
    X0_true = ml.ml_neg(2.625)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(X0, X0_true)), ml.ml_mtimes(100, ml.eps)), 4)
    X = ml.ml_mldivide(T, L)
    C = ml.diag(ml.ml_horzcat(1, 1, 0.75, 0.625))
    C = ml.ml_set(C, 0.25, 1, 3)
    C = ml.ml_set(C, 0.375, 2, 4)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(X, C), ml.inf), ml.ml_mtimes(10, ml.eps)), 5)
    x = chebfun('x')
    A = ml.ml_empty()
    for j in ml.ml_iter(ml.ml_colon(0, 6)):
        xj = ml.ml_add(ml.ml_neg(1), ml.ml_mrdivide(j, 4))
        A = ml.ml_horzcat(A, ml.max(0, ml.ml_sub(1, ml.ml_mtimes(4, ml.abs(ml.ml_sub(x, xj))))))
    u = ml.ml_mldivide(A, x)
    expected = ml.ml_vertcat(ml.ml_neg(0.999851249504164), ml.ml_neg(0.750297500991670), ml.ml_neg(0.498958746529156), ml.ml_neg(0.253867512891710), 0.014428798095994, 0.196152320507735, 0.700961919873066)
    err = ml.norm(ml.ml_sub(u, expected), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(1e3, ml.eps)), 6)
    f = chebfun((lambda x: ml.ml_rdivide(ml.sin(ml.ml_mtimes(20, x)), ml.ml_add(x, 1))), 'exps', ml.ml_horzcat(ml.ml_neg(1), 0), 'splitting', 'on')
    f = ml.ml_transpose(f)
    g = ml.ml_mldivide(3, f)
    op = (lambda x: ml.ml_rdivide(ml.sin(ml.ml_mtimes(20, x)), ml.ml_mtimes(3, ml.ml_add(x, 1))))
    g_vals = ml.feval(g, xr)
    g_exact = ml.ml_transpose(ml.ml_get(op, xr))
    err = ml.ml_sub(g_vals, g_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e5, ml.ml_dispatch('vscale', g)), ml.eps)), 7)
    f = chebfun((lambda x: ml.ml_rdivide(ml.ml_add(ml.ml_power(ml.sin(ml.ml_mtimes(100, x)), 2), 1), ml.ml_power(ml.ml_add(x, 1), 0.25))), 'exps', ml.ml_horzcat(ml.ml_neg(0.25), 0), 'splitting', 'on')
    f = ml.ml_transpose(f)
    g = ml.ml_mldivide(f, 3)
    err = ml.ml_sub(ml.ml_mtimes(f, g), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(err), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)), 8)
    f = chebfun((lambda x: ml.ml_rdivide(ml.ml_mtimes(3, ml.ml_add(ml.ml_power(x, 2), 3)), ml.ml_power(ml.ml_add(x, 1), 0.4))), 'exps', ml.ml_horzcat(ml.ml_neg(0.4), 0), 'splitting', 'on')
    g = chebfun((lambda x: ml.ml_rdivide(ml.ml_add(ml.ml_power(x, 2), 3), ml.ml_power(ml.ml_add(x, 1), 0.4))), 'exps', ml.ml_horzcat(ml.ml_neg(0.4), 0), 'splitting', 'on')
    h = ml.ml_mldivide(f, g)
    err = ml.ml_sub(h, ml.ml_mrdivide(1, 3))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)), 9)
    return pass_
