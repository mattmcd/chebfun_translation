"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/classicfun/test_isempty.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
unbndfun = LazySymbol('chebfun_target.translated.unbndfun._class', 'unbndfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isempty(pref: Any = _UNSET) -> Any:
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
    f = bndfun()
    pass_ = ml.ml_set(pass_, ml.isempty(f), 1)
    f = bndfun(ml.sin, data)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(f)), 2)
    f = bndfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))), data)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(f)), 3)
    f = ml.ml_horzcat(bndfun(ml.sin, data), bndfun(ml.sin, data))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(f)), 4)
    data = ml.ml_setfield(data, 'domain', ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.Inf))
    op = (lambda x: ml.ml_rdivide(ml.ml_sub(1, ml.exp(ml.ml_neg(ml.ml_power(x, 2)))), x))
    f = unbndfun(op, data)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(f)), 5)
    op = (lambda x: ml.ml_times(ml.ml_power(x, 2), ml.ml_sub(1, ml.exp(ml.ml_neg(ml.ml_power(x, 2))))))
    f = unbndfun(op, ml.struct('domain', ml.ml_getfield(data, 'domain'), 'exponents', ml.ml_horzcat(2, 2)), singPref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(f)), 6)
    data = ml.ml_setfield(data, 'domain', ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_mtimes(ml.ml_neg(3), ml.pi)))
    op = (lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_times(x, ml.exp(x)), ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), x)))
    f = unbndfun(op, data)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(f)), 7)
    return pass_
