"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/singfun/test_isequal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isequal(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    f = singfun()
    g = singfun()
    pass_ = ml.ml_set(pass_, ml.isequal(f, g), 1)
    f = singfun.zeroSingFun()
    g = singfun.zeroSingFun()
    pass_ = ml.ml_set(pass_, ml.isequal(f, g), 2)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(ml.ml_neg(1), 0))
    f = singfun((lambda x: ml.ml_rdivide(1, ml.ml_add(1, x))), data)
    g = singfun((lambda x: ml.ml_rdivide(1, ml.ml_add(1, x))), data)
    pass_ = ml.ml_set(pass_, ml.isequal(f, g), 3)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(ml.ml_neg(1), 0))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('pole', 'none')))
    f = singfun((lambda x: ml.ml_rdivide(1, ml.ml_add(1, x))), data, pref)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(ml.ml_neg(1.8), 0))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('sing', 'none')))
    g = singfun((lambda x: ml.ml_rdivide(1, ml.ml_add(1, x))), data, pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(f, g)), 4)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(ml.ml_neg(1), 0))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('pole', 'none')))
    f = singfun((lambda x: ml.ml_rdivide(ml.cos(x), ml.ml_add(1, x))), data, pref)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(ml.ml_neg(1), 0))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('pole', 'none')))
    g = singfun((lambda x: ml.ml_rdivide(ml.sin(x), ml.ml_add(1, x))), data, pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(f, g)), 5)
    return pass_
