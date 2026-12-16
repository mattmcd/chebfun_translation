"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/unbndfun/test_compose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
unbndfun = LazySymbol('chebfun_target.translated.unbndfun._class', 'unbndfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_compose(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    dom = ml.ml_horzcat(0, ml.Inf)
    domCheck = ml.ml_horzcat(0, 1e2)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    opf = (lambda x: ml.exp(ml.ml_neg(x)))
    opg = (lambda x: ml.sin(ml.exp(ml.ml_neg(x))))
    f = unbndfun(opf, ml.struct('domain', dom))
    g = ml.compose(f, ml.sin)
    gVals = ml.feval(g, x)
    gExact = ml.ml_get(opg, x)
    err = ml.ml_sub(gVals, gExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.eps), ml.get(g, 'vscale'))), 1)
    opf = (lambda x: ml.exp(ml.ml_neg(x)))
    opg = (lambda x: ml.ml_times(x, ml.exp(ml.ml_neg(x))))
    oph = (lambda x: ml.ml_times(ml.ml_add(x, 1), ml.exp(ml.ml_neg(x))))
    f = unbndfun(opf, ml.struct('domain', dom))
    g = unbndfun(opg, ml.struct('domain', dom))
    h = ml.compose(f, ml.ml_add, g)
    hVals = ml.feval(h, x)
    hExact = ml.ml_get(oph, x)
    err = ml.ml_sub(hVals, hExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.eps), ml.get(h, 'vscale'))), 2)
    opf = (lambda x: ml.exp(ml.ml_neg(x)))
    opg = (lambda x: ml.cos(x))
    oph = (lambda x: ml.cos(ml.exp(ml.ml_neg(x))))
    f = unbndfun(opf, ml.struct('domain', dom))
    g = bndfun(opg, ml.struct('domain', ml.ml_horzcat(ml.ml_neg(1), 1)))
    h = ml.compose(f, g)
    hVals = ml.feval(h, x)
    hExact = ml.ml_get(oph, x)
    err = ml.ml_sub(hVals, hExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.eps), ml.get(h, 'vscale'))), 3)
    return pass_
