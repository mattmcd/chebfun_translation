"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_splitting_abs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_splitting_abs(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(6178)
    pref = ml.ml_setfield(pref, 'splitting', ml.true)
    FF = ml.ml_cell((ml.abs, (lambda x: ml.ml_power(ml.abs(x), 5)), (lambda x: ml.abs(ml.sin(ml.ml_mtimes(10, x)))), (lambda x: ml.abs(ml.sin(ml.ml_mtimes(30, x))))))
    for j in ml.ml_iter(ml.ml_colon(1, ml.numel(FF))):
        k = 0
        F = ml.ml_cell_get(FF, j)
        f = chebfun(F, ml.ml_horzcat(ml.ml_neg(1), 1), pref)
        xx = ml.linspace(ml.ml_neg(1), 1)
        err = ml.norm(ml.ml_sub(ml.feval(f, xx), ml.feval(F, xx)), ml.inf)
        pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(50, ml.eps)), j, ml.ml_add(k, 1))
        pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(1000, ml.ml_getfield(pref, 'chebfuneps'))), j, ml.ml_add(k, 2))
    dom = ml.ml_horzcat(ml.ml_neg(1), 1)
    domCheck = ml.ml_horzcat(ml.ml_add(ml.ml_get(dom, 1), 0.1), ml.ml_sub(ml.ml_get(dom, 2), 0.1))
    pow1 = ml.ml_neg(0.5)
    pow2 = ml.ml_neg(0.2)
    op = (lambda dom=dom, pow1=pow1, pow2=pow2: (lambda x: ml.abs(ml.ml_times(ml.ml_times(ml.cos(ml.ml_mtimes(25, x)), ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), pow1)), ml.ml_power(ml.ml_sub(ml.ml_get(dom, 2), x), pow2)))))()
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(pow1, pow2), 'splitting', 'on')
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    vals_f = ml.feval(f, x)
    vals_check = ml.feval(op, x)
    err = ml.ml_sub(vals_f, vals_check)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(err, ml.mean(err)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e6, ml.eps), ml.norm(vals_check, ml.inf))), ml.ml_add(j, 1), ml.ML_COLON)
    dom = ml.ml_horzcat(0, ml.Inf)
    domCheck = ml.ml_horzcat(0, 100)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    op = (lambda x: ml.ml_add(0.75, ml.ml_rdivide(ml.sin(ml.ml_mtimes(10, x)), ml.exp(x))))
    opAbs = (lambda x: ml.abs(ml.ml_add(0.75, ml.ml_rdivide(ml.sin(ml.ml_mtimes(10, x)), ml.exp(x)))))
    f = chebfun(op, dom, 'splitting', 'on')
    g = ml.abs(f)
    gVals = ml.feval(g, x)
    gExact = ml.ml_get(opAbs, x)
    err = ml.ml_sub(gVals, gExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e6, ml.eps), ml.ml_dispatch('vscale', g))), ml.ml_add(j, 2), ml.ML_COLON)
    try:
        f = chebfun(op, dom, 'splitting', 1)
        pass_ = ml.ml_set(pass_, ml.false, ml.ml_add(ml.ml_end(pass_, 0, 2), 1), ml.ML_COLON)
    except Exception:
        pass_ = ml.ml_set(pass_, ml.true, ml.ml_add(ml.ml_end(pass_, 0, 2), 1), ml.ML_COLON)
    return pass_
