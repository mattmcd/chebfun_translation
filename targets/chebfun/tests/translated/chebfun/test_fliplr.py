"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_fliplr.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_fliplr(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    pref = ml.ml_setfield(pref, 'splitting', 1)
    seedRNG(7681)
    xr = ml.ml_sub(ml.ml_mtimes(2, ml.rand(50, 1)), 1)
    pass_ = ml.ml_set(pass_, ml.isempty(ml.fliplr(chebfun())), 1)
    f = chebfun((lambda x: ml.ml_times(ml.sin(x), ml.abs(ml.ml_sub(x, 0.1)))), ml.ml_horzcat(ml.ml_neg(1), 0.1, 1), pref)
    ff = ml.fliplr(ml.ml_transpose(f))
    ff_exact = (lambda x: ml.ml_transpose(ml.ml_times(ml.sin(ml.ml_neg(x)), ml.abs(ml.ml_sub(ml.ml_neg(x), 0.1)))))
    err = ml.ml_sub(ml.feval(ff, xr), ml.ml_get(ff_exact, xr))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', ff)), ml.eps)), 2)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.fliplr(ff), ml.ml_transpose(f)), 3)
    g = chebfun((lambda x: ml.ml_horzcat(ml.ml_times(ml.sin(x), ml.abs(ml.ml_sub(x, 0.1))), ml.ml_times(ml.cos(x), ml.sign(ml.ml_add(x, 0.2))))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.2), 0.1, 1), pref)
    gg = ml.fliplr(ml.ml_transpose(g))
    gg_exact = (lambda x: ml.ml_transpose(ml.ml_horzcat(ml.ml_times(ml.sin(ml.ml_neg(x)), ml.abs(ml.ml_sub(ml.ml_neg(x), 0.1))), ml.ml_times(ml.cos(ml.ml_neg(x)), ml.sign(ml.ml_add(ml.ml_neg(x), 0.2))))))
    err = ml.ml_sub(ml.feval(gg, xr), ml.ml_get(gg_exact, xr))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', gg)), ml.eps)), 4)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.fliplr(gg), ml.ml_transpose(g)), 5)
    ff = ml.fliplr(f)
    ff_exact = (lambda x: ml.ml_times(ml.sin(x), ml.abs(ml.ml_sub(x, 0.1))))
    err = ml.ml_sub(ml.feval(ff, xr), ml.ml_get(ff_exact, xr))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', ff)), ml.eps)), 6)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.fliplr(ff), f), 7)
    gg = ml.fliplr(g)
    gg_exact = (lambda x: ml.ml_horzcat(ml.ml_times(ml.cos(x), ml.sign(ml.ml_add(x, 0.2))), ml.ml_times(ml.sin(x), ml.abs(ml.ml_sub(x, 0.1)))))
    err = ml.ml_sub(ml.feval(gg, xr), ml.ml_get(gg_exact, xr))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', gg)), ml.eps)), 8)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.fliplr(gg), g), 9)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    seedRNG(6178)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(dom), ml.rand(100, 1)), ml.ml_get(dom, 1))
    pow = ml.ml_neg(0.5)
    op = (lambda dom=dom, pow=pow: (lambda x: ml.ml_times(ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), pow), ml.sin(ml.ml_mtimes(100, x))), ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 2)), pow))))()
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(pow, pow), 'splitting', 'on')
    g = ml.fliplr(f)
    vals_f = ml.feval(f, x)
    vals_g = ml.feval(g, x)
    err = ml.ml_sub(vals_f, vals_g)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.eps, ml.norm(vals_f, ml.inf))), 10)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    seedRNG(6178)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(dom), ml.rand(100, 1)), ml.ml_get(dom, 1))
    pow1 = ml.ml_neg(0.5)
    pow2 = ml.ml_neg(0.5)
    op = (lambda dom=dom, pow1=pow1, pow2=pow2: (lambda x: ml.ml_times(ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), pow1), ml.sin(ml.ml_mtimes(100, x))), ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 2)), pow2))))()
    opflip = (lambda dom=dom, pow1=pow1, pow2=pow2: (lambda x: ml.ml_times(ml.ml_times(ml.ml_power(ml.ml_sub(ml.ml_get(dom, 1), x), pow1), ml.sin(ml.ml_mtimes(100, ml.ml_sub(ml.sum(dom), x)))), ml.ml_power(ml.ml_sub(ml.ml_get(dom, 2), x), pow2))))()
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(pow1, pow2), 'splitting', 'off')
    f = ml.ml_transpose(f)
    g = ml.fliplr(f)
    vals_g = ml.feval(g, x)
    vals_exact = ml.ml_transpose(ml.feval(opflip, x))
    err = ml.ml_sub(vals_g, vals_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e4, ml.eps), ml.norm(vals_exact, ml.inf))), 11)
    return pass_
