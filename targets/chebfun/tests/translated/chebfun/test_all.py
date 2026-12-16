"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_all.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_all(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    f = chebfun((lambda x: ml.sin(x)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.all(f)), 1)
    f = chebfun((lambda x: ml.sin(ml.ml_sub(x, 0.1))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.all(f)), 2)
    f = chebfun((lambda x: ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    pass_ = ml.ml_set(pass_, ml.all(f), 3)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.sin(ml.ml_sub(x, 0.1)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), x)))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.all(f), ml.logical(ml.ml_horzcat(0, 0, 1))), 4)
    f = chebfun((lambda x: ml.ml_rdivide(ml.sin(x), ml.ml_add(x, 1))), 'exps', ml.ml_horzcat(ml.ml_neg(1), 0))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.all(f)), 5)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.Inf)
    op = (lambda x: ml.ml_add(ml.ml_times(ml.ml_power(x, 2), ml.ml_sub(1, ml.exp(ml.ml_neg(ml.ml_power(x, 2))))), 3))
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(2, 2))
    pass_ = ml.ml_set(pass_, ml.all(f), 6)
    return pass_
