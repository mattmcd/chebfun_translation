"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_sum.m via matlab-backends (NumPy)."""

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

def test_sum(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        f = testclass.make((lambda x: ml.ml_sub(ml.exp(x), 1)), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(f), 0.350402387287603)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), n, 1)
        f = testclass.make((lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(x, 2)))), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(f), ml.ml_mrdivide(ml.pi, 2))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), n, 2)
        f = testclass.make((lambda x: ml.cos(ml.ml_mtimes(1e4, x))), ml.ml_empty(), pref)
        exact = ml.ml_neg(6.112287777765043e-05)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_mrdivide(ml.abs(ml.ml_sub(ml.sum(f), exact)), ml.abs(exact)), ml.ml_mtimes(ml.ml_mtimes(1e6, ml.ml_dispatch('vscale', f)), ml.eps)), n, 3)
        z = ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), 6))
        f = testclass.make((lambda z=z: (lambda t: ml.sinh(ml.ml_mtimes(t, z))))(), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.sum(f)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), n, 4)
        a = 2
        b = ml.ml_neg(1j)
        f = testclass.make((lambda x: ml.ml_sub(ml.ml_times(x, ml.sin(ml.ml_power(x, 2))), 1)), ml.ml_empty(), pref)
        df = ml.diff(f)
        g = testclass.make((lambda x: ml.exp(ml.ml_neg(ml.ml_power(x, 2)))), ml.ml_empty(), pref)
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
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(ml.ml_add(ml.ml_mtimes(a, f), ml.ml_mtimes(b, g))), ml.ml_add(ml.ml_mtimes(a, ml.sum(f)), ml.ml_mtimes(b, ml.sum(g))))), ml.max(tol_f, tol_g)), n, 5)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(fdg), ml.ml_sub(ml.ml_sub(ml.feval(fg, 1), ml.feval(fg, ml.ml_neg(1))), ml.sum(gdf)))), ml.max(ml.ml_vertcat(tol_fdg, tol_gdf, tol_fg))), n, 6)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(df), ml.ml_sub(ml.feval(f, 1), ml.feval(f, ml.ml_neg(1))))), ml.max(tol_df, tol_f)), n, 7)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(dg), ml.ml_sub(ml.feval(g, 1), ml.feval(g, ml.ml_neg(1))))), ml.max(tol_dg, tol_g)), n, 8)
        f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.ml_power(x, 2), ml.exp(ml.ml_mtimes(1j, x)))), ml.ml_empty(), pref)
        I = ml.sum(f)
        I_exact = ml.ml_horzcat(0, ml.ml_mrdivide(2, 3), ml.ml_mtimes(2, ml.sin(1)))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.abs(ml.ml_sub(I, I_exact))), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))), n, 9)
        seedRNG(6178)
        x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
        g = ml.sum(f, 2)
        h = (lambda x: ml.ml_add(ml.ml_add(ml.sin(x), ml.ml_power(x, 2)), ml.exp(ml.ml_mtimes(1j, x))))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(h, x)), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))), n, 10)
        h = testclass.make((lambda x: ml.cos(x)))
        sumh2 = ml.sum(h, 2)
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(h, 'coeffs'), ml.ml_getfield(sumh2, 'coeffs'))), n, 11)
    return pass_
