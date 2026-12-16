"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_imag.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_imag(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    pref = ml.ml_setfield(pref, 'splitting', 1)
    seedRNG(7681)
    xr = ml.ml_sub(ml.ml_mtimes(2, ml.rand(1000, 1)), 1)
    f = chebfun()
    pass_ = ml.ml_set(pass_, ml.isempty(ml.imag(f)), 1)
    f = chebfun((lambda x: ml.ml_times(ml.exp(ml.ml_mtimes(1j, x)), ml.abs(ml.ml_sub(x, 0.1)))), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    imf = ml.imag(f)
    imf_exact = (lambda x: ml.ml_times(ml.sin(x), ml.abs(ml.ml_sub(x, 0.1))))
    err = ml.ml_sub(ml.feval(imf, xr), ml.ml_get(imf_exact, xr))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isreal(imf)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', imf)), ml.eps)))), 2)
    f = chebfun((lambda x: ml.ml_horzcat(ml.ml_times(ml.exp(ml.ml_mtimes(1j, x)), ml.abs(ml.ml_sub(x, 0.1))), ml.ml_times(ml.ml_mtimes(1j, ml.exp(ml.ml_mtimes(ml.ml_neg(1j), x))), ml.cos(x)))), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    imf = ml.imag(f)
    imf_exact = (lambda x: ml.ml_horzcat(ml.ml_times(ml.sin(x), ml.abs(ml.ml_sub(x, 0.1))), ml.ml_power(ml.cos(x), 2)))
    err = ml.ml_sub(ml.feval(imf, xr), ml.ml_get(imf_exact, xr))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isreal(imf)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', imf)), ml.eps)))), 3)
    f = chebfun((lambda x: ml.ml_times(ml.ml_mtimes(1j, ml.cos(x)), ml.abs(ml.ml_sub(x, 0.1)))), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    imf = ml.real(f)
    pass_ = ml.ml_set(pass_, ml.ml_dispatch('iszero', imf), 4)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    pow = ml.ml_neg(1.64)
    f = chebfun((lambda dom=dom, pow=pow: (lambda x: ml.ml_mtimes(1j, ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), pow))))(), dom, 'exps', ml.ml_horzcat(pow, 0), 'splitting', 'on')
    pass_ = ml.ml_set(pass_, ml.isequal(ml.imag(f), ml.ml_mtimes(ml.ml_neg(1j), f)), 5)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_mtimes(ml.ml_neg(3), ml.pi))
    domCheck = ml.ml_horzcat(ml.ml_neg(1e6), ml.ml_mtimes(ml.ml_neg(3), ml.pi))
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    op = (lambda x: ml.ml_add(ml.ml_times(x, ml.exp(x)), ml.ml_rdivide(ml.ml_mtimes(1j, ml.ml_sub(1, ml.exp(x))), x)))
    opg = (lambda x: ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), x))
    f = chebfun(op, dom)
    g = ml.imag(f)
    gVals = ml.feval(g, x)
    gExact = ml.ml_get(opg, x)
    err = ml.ml_sub(gVals, gExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(3e1, ml.eps), ml.ml_dispatch('vscale', f))), 6)
    return pass_
