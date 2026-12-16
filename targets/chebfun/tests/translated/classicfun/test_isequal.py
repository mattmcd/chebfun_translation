"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/classicfun/test_isequal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
unbndfun = LazySymbol('chebfun_target.translated.unbndfun._class', 'unbndfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isequal(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    singPref = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    singPref = pref
    singPref = ml.ml_setfield(singPref, 'blowup', ml.true)
    data = ml.ml_setfield(data, 'domain', ml.ml_horzcat(ml.ml_neg(2), 7))
    f = bndfun((lambda x: ml.sin(x)), data, pref)
    g = f
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isequal(f, g)) and ml.ml_bool(ml.isequal(g, f))), 1)
    g = bndfun((lambda x: ml.cos(x)), data, pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(f, g)), 2)
    g = bndfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))), data, pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(f, g)), 3)
    f = g
    pass_ = ml.ml_set(pass_, ml.isequal(f, g), 4)
    g = bndfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.exp(x))), data, pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(f, g)), 5)
    pow1 = ml.ml_neg(0.5)
    pow2 = ml.ml_neg(0.6)
    op1 = (lambda data=data, pow1=pow1: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(ml.ml_getfield(data, 'domain', False), 2)), pow1), ml.sin(x))))()
    op2 = (lambda data=data, pow2=pow2: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(ml.ml_getfield(data, 'domain', False), 2)), pow2), ml.ml_add(ml.ml_power(ml.cos(x), 2), 1))))()
    f = bndfun(op1, ml.struct('domain', ml.ml_getfield(data, 'domain'), 'exponents', ml.ml_horzcat(0, pow1)), pref)
    g = bndfun(op2, ml.struct('domain', ml.ml_getfield(data, 'domain'), 'exponents', ml.ml_horzcat(0, pow2)), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(f, g)), 6)
    data = ml.ml_setfield(data, 'domain', ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.Inf))
    op = (lambda x: ml.ml_rdivide(ml.ml_sub(1, ml.exp(ml.ml_neg(ml.ml_power(x, 2)))), x))
    f = unbndfun(op, data)
    pass_ = ml.ml_set(pass_, ml.isequal(f, f), 7)
    op = (lambda x: ml.ml_times(ml.ml_power(x, 2), ml.ml_sub(1, ml.exp(ml.ml_neg(ml.ml_power(x, 2))))))
    g = unbndfun(op, ml.struct('domain', ml.ml_getfield(data, 'domain'), 'exponents', ml.ml_horzcat(2, 2)), singPref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(f, g)), 8)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(g, f)), 9)
    data = ml.ml_setfield(data, 'domain', ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_mtimes(ml.ml_neg(3), ml.pi)))
    op = (lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_times(x, ml.exp(x)), ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), x)))
    f = unbndfun(op, data)
    pass_ = ml.ml_set(pass_, ml.isequal(f, f), 10)
    return pass_
