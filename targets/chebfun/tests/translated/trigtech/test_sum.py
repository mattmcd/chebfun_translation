"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_sum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_sum(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    testclass = trigtech()
    f = testclass.make((lambda x: ml.ml_sub(ml.exp(ml.sin(ml.ml_mtimes(ml.pi, x))), 1)), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(f), 0.532131755504017)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 1)
    f = testclass.make((lambda x: ml.ml_rdivide(3, ml.ml_sub(4, ml.cos(ml.ml_mtimes(ml.pi, x))))), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(f), 1.549193338482967)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 2)
    f = testclass.make((lambda x: ml.ml_add(1, ml.cos(ml.ml_mtimes(ml.ml_mtimes(1e4, ml.pi), x)))), ml.ml_empty(), pref)
    exact = 2
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_mrdivide(ml.abs(ml.ml_sub(ml.sum(f), exact)), exact), ml.ml_mtimes(ml.ml_mtimes(100, ml.ml_dispatch('vscale', f)), ml.eps)), 3)
    f = testclass.make((lambda x: ml.ml_add(1, ml.ml_mtimes(1j, ml.cos(ml.ml_mtimes(ml.ml_mtimes(40, ml.pi), x))))), ml.ml_empty(), pref)
    exact = 2
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_mrdivide(ml.abs(ml.ml_sub(ml.sum(f), exact)), exact), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 4)
    a = 2
    b = ml.ml_neg(1j)
    f = testclass.make((lambda x: ml.ml_sub(ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x))), 1)), ml.ml_empty(), pref)
    df = ml.diff(f)
    g = testclass.make((lambda x: ml.cos(ml.ml_mtimes(4, ml.sin(ml.ml_mtimes(ml.ml_mtimes(10, ml.pi), x))))), ml.ml_empty(), pref)
    dg = ml.diff(g)
    fg = ml.ml_times(f, g)
    gdf = ml.ml_times(g, df)
    fdg = ml.ml_times(f, dg)
    tol_f = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)
    tol_g = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)
    tol_df = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', df)), ml.eps)
    tol_dg = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', dg)), ml.eps)
    tol_fg = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', fg)), ml.eps)
    tol_fdg = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', fdg)), ml.eps)
    tol_gdf = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', gdf)), ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(ml.ml_add(ml.ml_mtimes(a, f), ml.ml_mtimes(b, g))), ml.ml_add(ml.ml_mtimes(a, ml.sum(f)), ml.ml_mtimes(b, ml.sum(g))))), ml.max(tol_f, tol_g)), 5)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(fdg), ml.ml_sub(ml.ml_sub(ml.feval(fg, 1), ml.feval(fg, ml.ml_neg(1))), ml.sum(gdf)))), ml.max(ml.ml_vertcat(tol_fdg, tol_gdf, tol_fg))), 6)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(df), ml.ml_sub(ml.feval(f, 1), ml.feval(f, ml.ml_neg(1))))), ml.max(tol_df, tol_f)), 7)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(dg), ml.ml_sub(ml.feval(g, 1), ml.feval(g, ml.ml_neg(1))))), ml.max(tol_dg, tol_g)), 8)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.ml_sub(1, ml.cos(ml.ml_mtimes(ml.ml_mtimes(1e2, ml.pi), x))), ml.sin(ml.cos(ml.ml_mtimes(ml.pi, x))))), ml.ml_empty(), pref)
    I = ml.sum(f)
    I_exact = ml.ml_horzcat(0, 2, 0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.abs(ml.ml_sub(I, I_exact))), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))), 9)
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    g = ml.sum(f, 2)
    h = (lambda x: ml.ml_add(ml.ml_sub(ml.ml_add(ml.sin(ml.ml_mtimes(ml.pi, x)), 1), ml.cos(ml.ml_mtimes(ml.ml_mtimes(1e2, ml.pi), x))), ml.sin(ml.cos(ml.ml_mtimes(ml.pi, x)))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(h, x)), ml.inf), ml.ml_mtimes(1e3, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))), 10)
    h = testclass.make((lambda x: ml.cos(ml.ml_mtimes(ml.pi, x))))
    sumh2 = ml.sum(h, 2)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(h, 'coeffs'), ml.ml_getfield(sumh2, 'coeffs'))), 11)
    return pass_
