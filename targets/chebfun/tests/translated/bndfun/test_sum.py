"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/bndfun/test_sum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_sum(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    seedRNG(6178)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(dom), ml.rand(1000, 1)), ml.ml_get(dom, 1))
    f = bndfun((lambda x: ml.ml_sub(ml.exp(x), 1)), ml.struct('domain', dom), pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(f), 1.087497823145222e3)), ml.ml_mtimes(ml.ml_mtimes(10, ml.get(f, 'vscale')), ml.eps)), 1)
    f = bndfun((lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(x, 2)))), ml.struct('domain', dom), pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(f), ml.ml_add(ml.atan(ml.ml_neg(ml.ml_get(dom, 1))), ml.atan(ml.ml_get(dom, 2))))), ml.ml_mtimes(ml.ml_mtimes(10, ml.get(f, 'vscale')), ml.eps)), 2)
    f = bndfun((lambda x: ml.cos(ml.ml_mtimes(1e4, x))), ml.struct('domain', dom), pref)
    exact = ml.ml_mrdivide(ml.ml_sub(ml.sin(ml.ml_mtimes(1e4, ml.ml_get(dom, 2))), ml.sin(ml.ml_mtimes(1e4, ml.ml_get(dom, 1)))), 1e4)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(f), exact)), ml.ml_mtimes(ml.ml_mtimes(100, ml.get(f, 'vscale')), ml.eps)), 3)
    z = ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), 6))
    f = bndfun((lambda z=z: (lambda t: ml.sinh(ml.ml_mtimes(t, z))))(), ml.struct('domain', dom), pref)
    exact = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_sub(ml.cos(ml.ml_sub(ml.sqrt(3), 1j)), ml.cos(ml.ml_sub(ml.ml_mrdivide(ml.ml_mtimes(7, ml.sqrt(3)), 2), ml.ml_mrdivide(7j, 2)))), ml.ml_add(ml.sqrt(3), 1j)), 1j), 2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(f), exact)), ml.ml_mtimes(ml.ml_mtimes(10, ml.get(f, 'vscale')), ml.eps)), 4)
    a = 2
    b = ml.ml_neg(1j)
    f = bndfun((lambda x: ml.ml_sub(ml.ml_times(x, ml.sin(ml.ml_power(x, 2))), 1)), ml.struct('domain', dom), pref)
    df = ml.diff(f)
    g = bndfun((lambda x: ml.exp(ml.ml_neg(ml.ml_power(ml.ml_mrdivide(x, 10), 2)))), ml.struct('domain', dom), pref)
    dg = ml.diff(g)
    fg = ml.ml_times(f, g)
    gdf = ml.ml_times(g, df)
    fdg = ml.ml_times(f, dg)
    tol_f = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.get(f, 'vscale'), ml.eps)))
    tol_g = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.get(g, 'vscale'), ml.eps)))
    tol_fg = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.get(fg, 'vscale'), ml.eps)))
    tol_df = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.get(df, 'vscale'), ml.eps)))
    tol_dg = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.get(dg, 'vscale'), ml.eps)))
    tol_gdf = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.get(gdf, 'vscale'), ml.eps)))
    tol_fdg = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.get(fdg, 'vscale'), ml.eps)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(ml.ml_add(ml.ml_mtimes(a, f), ml.ml_mtimes(b, g))), ml.ml_add(ml.ml_mtimes(a, ml.sum(f)), ml.ml_mtimes(b, ml.sum(g))))), ml.max(tol_f, tol_g)), 5)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(fdg), ml.ml_sub(ml.ml_sub(ml.feval(fg, ml.ml_get(dom, 2)), ml.feval(fg, ml.ml_get(dom, 1))), ml.sum(gdf)))), ml.max(ml.ml_vertcat(tol_fdg, tol_fg, tol_gdf))), 6)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(df), ml.ml_sub(ml.feval(f, ml.ml_get(dom, 2)), ml.feval(f, ml.ml_get(dom, 1))))), ml.max(tol_df, tol_f)), 7)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(dg), ml.ml_sub(ml.feval(g, ml.ml_get(dom, 2)), ml.feval(g, ml.ml_get(dom, 1))))), ml.max(tol_dg, tol_g)), 8)
    f = bndfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.ml_power(x, 2), ml.exp(ml.ml_mtimes(1j, x)))), ml.struct('domain', dom), pref)
    I = ml.sum(f)
    I_exact = ml.ml_horzcat(ml.ml_sub(ml.cos(ml.ml_get(dom, 1)), ml.cos(ml.ml_get(dom, 2))), ml.ml_mrdivide(ml.ml_sub(ml.ml_mpower(ml.ml_get(dom, 2), 3), ml.ml_mpower(ml.ml_get(dom, 1), 3)), 3), ml.ml_mtimes(1j, ml.ml_sub(ml.exp(ml.ml_mtimes(1j, ml.ml_get(dom, 1))), ml.exp(ml.ml_mtimes(1j, ml.ml_get(dom, 2))))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.abs(ml.ml_sub(I, I_exact))), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.get(f, 'vscale'), ml.eps)))), 9)
    g = ml.sum(f, 2)
    h = (lambda x: ml.ml_add(ml.ml_add(ml.sin(x), ml.ml_power(x, 2)), ml.exp(ml.ml_mtimes(1j, x))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(h, x)), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.get(g, 'vscale'), ml.eps)))), 10)
    h = bndfun((lambda x: ml.cos(x)), ml.struct('domain', dom), pref)
    sumh2 = ml.sum(h, 2)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.feval(h, x), ml.feval(sumh2, x))), 11)
    pow = ml.ml_neg(0.5)
    op = (lambda dom=dom, pow=pow: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), pow), ml.sin(x))))()
    pref = ml.ml_setfield(pref, 'blowup', ml.true)
    data = ml.ml_setfield(data, 'domain', dom)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(pow, 0))
    f = bndfun(op, data, pref)
    I = ml.sum(f)
    I_exact = ml.ml_neg(1.92205524578386613)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(I, I_exact)), ml.ml_mtimes(ml.ml_mtimes(200, ml.eps), ml.abs(I_exact))), 12)
    return pass_
