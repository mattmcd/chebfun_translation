"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_isfinite.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isfinite(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    f = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    f = chebfun((lambda x: ml.sin(x)))
    pass_ = ml.ml_set(pass_, ml.isfinite(f), 1)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))))
    pass_ = ml.ml_set(pass_, ml.isfinite(f), 2)
    _nested_tmp = ml.ml_set(ml.ml_getfield_or_empty(f, 'pointValues'), ml.Inf, 1, 1)
    f = ml.ml_setfield(f, 'pointValues', _nested_tmp)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isfinite(f)), 3)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    pow = ml.ml_neg(1.64)
    f = chebfun((lambda dom=dom, pow=pow: (lambda x: ml.ml_times(ml.sin(ml.ml_mtimes(100, x)), ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), pow))))(), dom, 'exps', ml.ml_horzcat(pow, 0), 'splitting', 'on')
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isfinite(f)), 4)
    dom = ml.ml_horzcat(0, ml.Inf)
    op = (lambda x: ml.ml_add(0.75, ml.ml_rdivide(ml.sin(ml.ml_mtimes(10, x)), ml.exp(x))))
    f = chebfun(op, dom, 'splitting', 'on')
    pass_ = ml.ml_set(pass_, ml.isfinite(f), 5)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_mtimes(ml.ml_neg(3), ml.pi))
    op = (lambda dom=dom: (lambda x: ml.ml_rdivide(ml.ml_times(x, ml.ml_add(5, ml.exp(ml.ml_power(x, 3)))), ml.ml_sub(ml.ml_get(dom, 2), x))))()
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(0, ml.ml_neg(1)))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isfinite(f)), 6)
    return pass_
