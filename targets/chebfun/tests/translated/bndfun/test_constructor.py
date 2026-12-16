"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/bndfun/test_constructor.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_constructor(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    def F(x: Any = _UNSET) -> Any:
        y = ml.ml_empty()
        if ml.ml_bool(ml.any(ml.ml_eq(ml.abs(x), 1))):
            ml.error('Extrapolate should prevent endpoint evaluation.')
        y = ml.sin(x)
        return y

    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    seedRNG(6178)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(dom), ml.rand(100, 1)), ml.ml_get(dom, 1))
    f = (lambda x: ml.ml_rdivide(ml.sin(x), x))
    g = bndfun(f, ml.struct('domain', dom), pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(1, ml.feval(g, 0))), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.get(g, 'vscale'), ml.eps)))), 1)
    f = (lambda x: ml.ml_horzcat(ml.ml_rdivide(ml.sin(x), x), ml.ml_rdivide(ml.sin(ml.ml_sub(x, 3)), ml.ml_sub(x, 3))))
    g = bndfun(f, ml.struct('domain', dom), pref)
    gv = ml.ml_horzcat(ml.feval(g, 0), ml.feval(g, 3))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ones(1, 2), ml.ml_horzcat(ml.ml_get(gv, 1), ml.ml_get(gv, 4))), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.get(g, 'vscale'), ml.eps)))), 2)
    try:
        f = (lambda x: ml.ml_add(x, ml.NaN))
        bndfun(f, ml.struct('domain', dom), pref)
        pass_ = ml.ml_set(pass_, ml.false, 3)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'message'), 'Too many NaNs/Infs to handle.'), 3)
    try:
        f = (lambda x: ml.ml_add(x, ml.Inf))
        bndfun(f, ml.struct('domain', dom), pref)
        pass_ = ml.ml_set(pass_, ml.false, 4)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'message'), 'Too many NaNs/Infs to handle.'), 4)
    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'techPrefs'), 'extrapolate', 1)
    pref = ml.ml_setfield(pref, 'techPrefs', _nested_tmp)
    try:
        bndfun((lambda x: ml.ml_horzcat(F(x), F(x))), ml.struct('domain', dom), pref)
        pass_ = ml.ml_set(pass_, ml.true, 5)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.false, 5)
    powl = ml.ml_neg(0.5)
    powr = ml.ml_neg(1.6)
    op = (lambda dom=dom, powl=powl, powr=powr: (lambda x: ml.ml_times(ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), powl), ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 2)), powr)), ml.sin(x))))()
    pref = ml.ml_setfield(pref, 'blowup', ml.true)
    data = ml.ml_setfield(data, 'domain', dom)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(powl, powr))
    f = bndfun(op, data, pref)
    vals_f = ml.feval(f, x)
    vals_exact = ml.feval(op, x)
    err = ml.ml_sub(vals_f, vals_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e3, ml.eps), ml.norm(vals_exact, ml.inf))), 6)
    return pass_
