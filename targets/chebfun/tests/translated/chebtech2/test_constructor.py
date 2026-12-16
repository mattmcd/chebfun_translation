"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech2/test_constructor.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_constructor(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    def F(x: Any = _UNSET) -> Any:
        y = ml.ml_empty()
        if ml.ml_bool(ml.any(ml.ml_eq(ml.abs(x), 1))):
            ml.error('Extrapolate should prevent endpoint evaluation.')
        y = ml.sin(x)
        return y

    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(pref, 'chebfuneps'))
    data = chebtech.parseDataInputs(ml.struct())
    pref = ml.ml_setfield(pref, 'extrapolate', 0)
    pref = ml.ml_setfield(pref, 'refinementFunction', 'nested')
    f = (lambda x: ml.sin(x))
    g = ml.ml_dispatch('populate', chebtech2(), f, data, pref)
    x = chebtech2.chebpts(ml.length(ml.ml_getfield(g, 'coeffs')))
    values = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, x), values), ml.inf), tol), 1)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('vscale', g), ml.sin(1))), ml.eps)) and ml.ml_bool(ml.ml_getfield(g, 'ishappy')))) and ml.ml_bool(ml.ml_lt(ml.eps, tol))), 2)
    pref = ml.ml_setfield(pref, 'extrapolate', 1)
    pref = ml.ml_setfield(pref, 'refinementFunction', 'nested')
    g = ml.ml_dispatch('populate', chebtech2(), f, data, pref)
    x = chebtech2.chebpts(ml.length(ml.ml_getfield(g, 'coeffs')))
    values = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, x), values), ml.inf), tol), 3)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('vscale', g), ml.sin(1)), ml.inf), tol)) and ml.ml_bool(ml.logical(ml.eps))), 4)
    pref = ml.ml_setfield(pref, 'extrapolate', 0)
    pref = ml.ml_setfield(pref, 'refinementFunction', 'resampling')
    g = ml.ml_dispatch('populate', chebtech2(), f, data, pref)
    x = chebtech2.chebpts(ml.length(ml.ml_getfield(g, 'coeffs')))
    values = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, x), values), ml.inf), tol), 5)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('vscale', g), ml.sin(1))), ml.eps)) and ml.ml_bool(ml.logical(ml.eps))), 6)
    pref = ml.ml_setfield(pref, 'extrapolate', 1)
    pref = ml.ml_setfield(pref, 'refinementFunction', 'resampling')
    g = ml.ml_dispatch('populate', chebtech2(), f, data, pref)
    x = chebtech2.chebpts(ml.length(ml.ml_getfield(g, 'coeffs')))
    values = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, x), values), ml.inf), tol), 7)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('vscale', g), ml.sin(1)), ml.inf), tol)) and ml.ml_bool(ml.logical(ml.eps))), 8)
    pref = ml.ml_setfield(pref, 'extrapolate', 0)
    pref = ml.ml_setfield(pref, 'refinementFunction', 'nested')
    f = (lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x)))
    g = ml.ml_dispatch('populate', chebtech2(), f, data, pref)
    x = chebtech2.chebpts(ml.length(ml.ml_getfield(g, 'coeffs')))
    values = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, x), values), ml.inf), tol), 9)
    pref = ml.ml_setfield(pref, 'extrapolate', 1)
    pref = ml.ml_setfield(pref, 'refinementFunction', 'nested')
    g = ml.ml_dispatch('populate', chebtech2(), f, data, pref)
    x = chebtech2.chebpts(ml.length(ml.ml_getfield(g, 'coeffs')))
    values = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, x), values), ml.inf), tol), 10)
    pref = ml.ml_setfield(pref, 'extrapolate', 0)
    pref = ml.ml_setfield(pref, 'refinementFunction', 'resampling')
    g = ml.ml_dispatch('populate', chebtech2(), f, data, pref)
    x = chebtech2.chebpts(ml.length(ml.ml_getfield(g, 'coeffs')))
    values = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, x), values), ml.inf), tol), 11)
    pref = ml.ml_setfield(pref, 'extrapolate', 1)
    pref = ml.ml_setfield(pref, 'refinementFunction', 'resampling')
    g = ml.ml_dispatch('populate', chebtech2(), f, data, pref)
    x = chebtech2.chebpts(ml.length(ml.ml_getfield(g, 'coeffs')))
    values = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, x), values), ml.inf), tol), 12)
    try:
        f = (lambda x: ml.ml_add(x, ml.NaN))
        ml.ml_dispatch('populate', chebtech2(), f, data, pref)
        pass_ = ml.ml_set(pass_, ml.false, 13)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'message'), 'Too many NaNs/Infs to handle.'), 13)
    try:
        f = (lambda x: ml.ml_add(x, ml.Inf))
        ml.ml_dispatch('populate', chebtech2(), f, data, pref)
        pass_ = ml.ml_set(pass_, ml.false, 14)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'message'), 'Too many NaNs/Infs to handle.'), 14)
    pref = ml.ml_setfield(pref, 'extrapolate', 1)
    try:
        ml.ml_dispatch('populate', chebtech2(), (lambda x: ml.ml_horzcat(F(x), F(x))), data, pref)
        pass_ = ml.ml_set(pass_, ml.true, 15)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.false, 15)
    pref = ml.ml_setfield(pref, 'extrapolate', 0)
    try:
        pref = ml.ml_setfield(pref, 'minSamples', 8)
        pref = ml.ml_setfield(pref, 'maxLength', 8)
        ml.ml_dispatch('populate', chebtech2(), ml.sin, data, pref)
        pass_ = ml.ml_set(pass_, ml.true, 16)
    except Exception:
        pass_ = ml.ml_set(pass_, ml.false, 16)
    f = chebtech2((lambda x: ml.ml_gt(x, ml.ml_neg(2))))
    g = chebtech2(1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(f, g)), ml.eps), 17)
    f = chebtech2((lambda x: ml.ml_lt(x, ml.ml_neg(2))))
    g = chebtech2(0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(f, g)), ml.eps), 18)
    return pass_
