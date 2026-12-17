"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/singfun/test_sum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_sum(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    a = 0.64
    b = ml.ml_neg(0.64)
    c = 1.28
    d = ml.ml_neg(1.28)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(a, 0))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('root', 'none')))
    f = singfun((lambda a=a: (lambda x: ml.ml_times(ml.ml_power(ml.ml_add(1, x), a), ml.exp(x))))(), data, pref)
    I = ml.sum(f)
    I_exact = 2.7263886326217359442
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(I, I_exact)), ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.abs(I_exact))), 1)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(d, 0))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('sing', 'none')))
    f = singfun((lambda d=d: (lambda x: ml.ml_times(ml.ml_power(ml.ml_add(1, x), d), ml.sin(x))))(), data, pref)
    I = ml.sum(f)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isinf(I)) and ml.ml_bool(ml.ml_eq(ml.sign(I), ml.sign(ml.sin(ml.ml_neg(1)))))), 2)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(0, c))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('none', 'root')))
    f = singfun((lambda c=c: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(1, x), c), ml.cos(x))))(), data, pref)
    I = ml.sum(f)
    I_exact = 1.7756234306626192717
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(I, I_exact)), ml.ml_mtimes(ml.eps, ml.abs(I_exact))), 3)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(0, b))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('none', 'sing')))
    f = singfun((lambda b=b: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(1, x), b), ml.ml_power(x, 5))))(), data, pref)
    I = ml.sum(f)
    I_exact = 1.2101935306745953520
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(I, I_exact)), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.eps), ml.abs(I_exact))), 4)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(b, c))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('sing', 'root')))
    f = singfun((lambda b=b, c=c: (lambda x: ml.ml_times(ml.ml_times(ml.ml_power(ml.ml_add(1, x), b), ml.sin(x)), ml.ml_power(ml.ml_sub(1, x), c))))(), data, pref)
    I = ml.sum(f)
    I_exact = ml.ml_neg(3.8210796477539148513)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(I, I_exact)), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.eps), ml.abs(I_exact))), 5)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(b, b))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('sing', 'sing')))
    f = singfun((lambda b=b: (lambda x: ml.ml_times(ml.sin(x), ml.ml_power(ml.ml_sub(1, ml.ml_power(x, 2)), b))))(), data, pref)
    I = ml.sum(f)
    I_exact = 0
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(I, I_exact)), ml.ml_mtimes(10, ml.eps)), 6)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(0, 0))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('none', 'none')))
    f = singfun((lambda x: ml.ml_times(ml.ml_times(ml.exp(x), ml.ml_power(x, 3)), ml.sin(ml.ml_mtimes(2, x)))), data, pref)
    I = ml.sum(f)
    I_exact = 0.644107794617991224
    err = ml.abs(ml.ml_sub(I, I_exact))
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.abs(I_exact))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 7)
    return pass_
