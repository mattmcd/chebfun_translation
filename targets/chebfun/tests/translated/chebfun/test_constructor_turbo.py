"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_constructor_turbo.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_constructor_turbo(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    f_plain = chebfun(ml.exp, pref)
    f_turbo = chebfun(ml.exp, 'turbo')
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(f_turbo), ml.ml_mtimes(2, ml.length(f_plain))), 1)
    f_plain = chebfun((lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_rdivide(1, ml.ml_add(x, 5)))), pref)
    f_turbo = chebfun((lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_rdivide(1, ml.ml_add(x, 5)))), 'turbo')
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(f_turbo), ml.ml_mtimes(2, ml.length(f_plain))), 2)
    f = chebfun(ml.exp, 75, 'turbo')
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(f), 75), 3)
    f = chebfun((lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_rdivide(1, ml.ml_add(x, 5)))), 75, 'turbo')
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(f), 75), 4)
    f_plain = chebfun(ml.exp, ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    f_turbo = chebfun(ml.exp, ml.ml_horzcat(ml.ml_neg(1), 0, 1), 'turbo')
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(f_turbo), ml.ml_mtimes(2, ml.length(f_plain))), 5)
    f_plain = chebfun((lambda x: ml.ml_times(ml.exp(x), ml.sign(x))), 'splitting', 'on', pref)
    f_turbo = chebfun((lambda x: ml.ml_times(ml.exp(x), ml.sign(x))), 'splitting', 'on', 'turbo')
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(f_turbo), ml.ml_mtimes(2, ml.length(f_plain))), 6)
    f_plain = chebfun((lambda x: ml.ml_times(ml.sin(x), ml.sqrt(ml.ml_add(1, x)))), 'exps', ml.ml_horzcat(0.5, 0), pref)
    f_turbo = chebfun((lambda x: ml.ml_times(ml.sin(x), ml.sqrt(ml.ml_add(1, x)))), 'exps', ml.ml_horzcat(0.5, 0), 'turbo')
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(f_turbo), ml.ml_mtimes(2, ml.length(f_plain))), 7)
    return pass_
