"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/unbndfun/test_innerProduct.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')
unbndfun = LazySymbol('chebfun_target.translated.unbndfun._class', 'unbndfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_innerProduct(pref: Any = _UNSET) -> Any:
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
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.Inf)
    opf = (lambda x: ml.ml_sub(2, ml.exp(ml.ml_neg(ml.ml_power(x, 2)))))
    opg = (lambda x: ml.exp(ml.ml_neg(ml.ml_power(x, 2))))
    f = unbndfun(opf, ml.struct('domain', dom))
    g = unbndfun(opg, ml.struct('domain', dom))
    I = ml.ml_dispatch('innerProduct', f, g)
    IExact = ml.ml_mrdivide(ml.ml_mtimes(ml.sqrt(ml.pi), ml.ml_sub(4, ml.sqrt(2))), 2)
    err = ml.abs(ml.ml_sub(I, IExact))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(2e7, ml.max(ml.ml_mtimes(ml.eps, ml.get(f, 'vscale')), ml.ml_mtimes(ml.eps, ml.get(g, 'vscale'))))), 1)
    dom = ml.ml_horzcat(1, ml.Inf)
    opf = (lambda x: x)
    opg = (lambda x: ml.exp(ml.ml_neg(x)))
    pref = chebfunpref()
    f = unbndfun(opf, ml.struct('domain', dom, 'exponents', ml.ml_horzcat(0, 1)), pref)
    g = unbndfun(opg, ml.struct('domain', dom))
    ml.warning('off', 'CHEBFUN:UNBNDFUN:sum:slowDecay')
    I = ml.ml_dispatch('innerProduct', f, g)
    ml.warning('off', 'CHEBFUN:UNBNDFUN:sum:slowDecay')
    IExact = ml.ml_mtimes(2, ml.exp(ml.ml_neg(1)))
    err = ml.abs(ml.ml_sub(I, IExact))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(2e8, ml.max(ml.ml_mtimes(ml.eps, ml.get(f, 'vscale')), ml.ml_mtimes(ml.eps, ml.get(g, 'vscale'))))), 2)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_mtimes(ml.ml_neg(3), ml.pi))
    opf = (lambda x: ml.ml_rdivide(1, x))
    opg = (lambda x: ml.ml_rdivide(2, x))
    f = unbndfun(opf, ml.struct('domain', dom))
    g = unbndfun(opg, ml.struct('domain', dom))
    I = ml.ml_dispatch('innerProduct', f, g)
    IExact = ml.ml_mrdivide(2, ml.ml_mtimes(3, ml.pi))
    err = ml.abs(ml.ml_sub(I, IExact))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(1e5, ml.eps), ml.get(f, 'vscale'))), 3)
    return pass_
