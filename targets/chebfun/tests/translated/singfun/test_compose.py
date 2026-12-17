"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/singfun/test_compose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_compose(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    seedRNG(6178)
    d = 2
    x = ml.ml_sub(ml.ml_mtimes(ml.ml_mtimes(2, ml.ml_sub(1, ml.ml_mpower(10, ml.ml_neg(d)))), ml.rand(100, 1)), ml.ml_sub(1, ml.ml_mpower(10, ml.ml_neg(d))))
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(ml.ml_neg(1), 0))
    f = singfun((lambda x: ml.ml_rdivide(ml.sin(x), ml.ml_add(x, 1))), data, pref)
    g = singfun((lambda x: ml.ml_rdivide(ml.cos(x), ml.ml_add(x, 1))), data, pref)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(ml.ml_neg(1), 0))
    h = ml.compose(f, ml.ml_add, g, data, pref)
    op = (lambda x: ml.ml_rdivide(ml.ml_add(ml.sin(x), ml.cos(x)), ml.ml_add(x, 1)))
    hVals = ml.feval(h, x)
    hExact = ml.ml_get(op, x)
    err = ml.ml_sub(hVals, hExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e3, ml.eps), ml.get(h, 'vscale'))), 1)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(0.5, 0))
    f = singfun((lambda x: ml.sqrt(ml.ml_add(x, 1))), data, pref)
    h = ml.compose(f, ml.sin)
    op = (lambda x: ml.sin(ml.sqrt(ml.ml_add(x, 1))))
    hVals = ml.feval(h, x)
    hExact = ml.ml_get(op, x)
    err = ml.ml_sub(hVals, hExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.eps), ml.get(h, 'vscale'))), 2)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(0.5, 0))
    f = singfun((lambda x: ml.sqrt(ml.ml_add(x, 1))), data, pref)
    g = chebtech2((lambda x: ml.cos(x)))
    h = ml.compose(f, g)
    op = (lambda x: ml.cos(ml.sqrt(ml.ml_add(x, 1))))
    hVals = ml.feval(h, x)
    hExact = ml.ml_get(op, x)
    err = ml.ml_sub(hVals, hExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e4, ml.eps), ml.get(h, 'vscale'))), 3)
    return pass_
