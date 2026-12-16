"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_real.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_real(pref: Any = _UNSET) -> Any:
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
    pass_ = ml.ml_set(pass_, ml.isempty(ml.real(f)), 1)
    f = chebfun((lambda x: ml.ml_times(ml.exp(ml.ml_mtimes(1j, x)), ml.abs(ml.ml_sub(x, 0.1)))), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    ref = ml.real(f)
    ref_exact = (lambda x: ml.ml_times(ml.cos(x), ml.abs(ml.ml_sub(x, 0.1))))
    err = ml.ml_sub(ml.feval(ref, xr), ml.ml_get(ref_exact, xr))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isreal(ref)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', ref)), ml.eps)))), 2)
    f = chebfun((lambda x: ml.ml_horzcat(ml.ml_times(ml.exp(ml.ml_mtimes(1j, x)), ml.abs(ml.ml_sub(x, 0.1))), ml.ml_times(ml.ml_mtimes(1j, ml.exp(ml.ml_mtimes(ml.ml_neg(1j), x))), ml.cos(x)))), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    ref = ml.real(f)
    ref_exact = (lambda x: ml.ml_horzcat(ml.ml_times(ml.cos(x), ml.abs(ml.ml_sub(x, 0.1))), ml.ml_times(ml.sin(x), ml.cos(x))))
    err = ml.ml_sub(ml.feval(ref, xr), ml.ml_get(ref_exact, xr))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isreal(ref)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e3, ml.ml_dispatch('vscale', ref)), ml.eps)))), 3)
    f = chebfun((lambda x: ml.ml_times(ml.ml_mtimes(1j, ml.cos(x)), ml.abs(ml.ml_sub(x, 0.1)))), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    ref = ml.real(f)
    pass_ = ml.ml_set(pass_, ml.ml_dispatch('iszero', ref), 4)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    pow = ml.ml_neg(1.64)
    f = chebfun((lambda dom=dom, pow=pow: (lambda x: ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), pow)))(), dom, 'exps', ml.ml_horzcat(pow, 0), 'splitting', 'on')
    pass_ = ml.ml_set(pass_, ml.isequal(ml.real(f), f), 5)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_mtimes(ml.ml_neg(3), ml.pi))
    domCheck = ml.ml_horzcat(ml.ml_neg(1e6), ml.ml_mtimes(ml.ml_neg(3), ml.pi))
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    op = (lambda x: ml.ml_add(ml.ml_times(x, ml.exp(x)), ml.ml_rdivide(ml.ml_mtimes(1j, ml.ml_sub(1, ml.exp(x))), x)))
    opg = (lambda x: ml.ml_times(x, ml.exp(x)))
    f = chebfun(op, dom)
    g = ml.real(f)
    gVals = ml.feval(g, x)
    gExact = ml.ml_get(opg, x)
    err = ml.ml_sub(gVals, gExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', f))), 6)
    return pass_
