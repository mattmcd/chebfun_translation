"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/singfun/test_isfinite.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isfinite(pref: Any = _UNSET) -> Any:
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
    pass_ = ml.ml_set(pass_, ml.isfinite(f), 1)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(d, 0))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('sing', 'none')))
    f = singfun((lambda d=d: (lambda x: ml.ml_times(ml.ml_power(ml.ml_add(1, x), d), ml.sin(x))))(), data, pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isfinite(f)), 2)
    return pass_
