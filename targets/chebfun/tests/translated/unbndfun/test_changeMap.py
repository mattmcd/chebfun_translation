"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/unbndfun/test_changeMap.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')
unbndfun = LazySymbol('chebfun_target.translated.unbndfun._class', 'unbndfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_changeMap(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    singPref = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    singPref = pref
    singPref = ml.ml_setfield(singPref, 'blowup', ml.true)
    seedRNG(6178)
    dom = ml.ml_horzcat(1, ml.Inf)
    domCheck = ml.ml_horzcat(1, 1e2)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    domNew = ml.ml_horzcat(7, ml.Inf)
    xNew = ml.ml_sub(ml.ml_add(ml.ml_get(domNew, 1), x), ml.ml_get(dom, 1))
    op = (lambda x: ml.ml_rdivide(ml.ml_sub(1, ml.exp(ml.ml_neg(x))), x))
    f = unbndfun(op, ml.struct('domain', dom))
    g = ml.ml_dispatch('changeMap', f, domNew)
    fVals = ml.feval(f, x)
    gVals = ml.feval(g, xNew)
    err = ml.ml_sub(fVals, gVals)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.eps), ml.get(f, 'vscale'))), 1)
    op = (lambda x: ml.ml_times(x, ml.ml_add(5, ml.exp(ml.ml_neg(ml.ml_power(x, 3))))))
    f = unbndfun(op, ml.struct('domain', dom, 'exponents', ml.ml_horzcat(0, 1)), singPref)
    g = ml.ml_dispatch('changeMap', f, domNew)
    fVals = ml.feval(f, x)
    gVals = ml.feval(g, xNew)
    err = ml.ml_sub(fVals, gVals)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.eps), ml.get(f, 'vscale'))), 2)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_mtimes(ml.ml_neg(3), ml.pi))
    domCheck = ml.ml_horzcat(ml.ml_neg(1e6), ml.ml_mtimes(ml.ml_neg(3), ml.pi))
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    domNew = ml.ml_horzcat(ml.ml_neg(ml.Inf), 200)
    xNew = ml.ml_sub(ml.ml_add(ml.ml_get(domNew, 2), x), ml.ml_get(dom, 2))
    op = (lambda x: ml.ml_times(x, ml.exp(x)))
    f = unbndfun(op, ml.struct('domain', dom))
    fVals = ml.feval(f, x)
    g = ml.ml_dispatch('changeMap', f, domNew)
    gVals = ml.feval(g, xNew)
    err = ml.ml_sub(fVals, gVals)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.eps, ml.get(f, 'vscale'))), 3)
    op = (lambda dom=dom: (lambda x: ml.ml_rdivide(ml.ml_times(x, ml.ml_add(5, ml.exp(ml.ml_power(x, 3)))), ml.ml_sub(ml.ml_get(dom, 2), x))))()
    f = unbndfun(op, ml.struct('domain', dom, 'exponents', ml.ml_horzcat(0, ml.ml_neg(1))), singPref)
    fVals = ml.feval(f, x)
    g = ml.ml_dispatch('changeMap', f, domNew)
    gVals = ml.feval(g, xNew)
    err = ml.ml_sub(fVals, gVals)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.eps, ml.get(f, 'vscale'))), 4)
    return pass_
