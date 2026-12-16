"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_isempty.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isempty(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    f = chebfun()
    pass_ = ml.ml_set(pass_, ml.isempty(f), 1)
    f = chebfun(ml.ml_empty())
    pass_ = ml.ml_set(pass_, ml.isempty(f), 2)
    f = chebfun(ml.sin, 0)
    pass_ = ml.ml_set(pass_, ml.isempty(f), 3)
    f = chebfun(ml.ml_empty(), ml.ml_horzcat(ml.ml_neg(2), 2), pref)
    pass_ = ml.ml_set(pass_, ml.isempty(f), 4)
    f = chebfun(ml.ml_empty(), ml.ml_horzcat(ml.pi, 42), pref)
    pass_ = ml.ml_set(pass_, ml.isempty(f), 5)
    f = chebfun(ml.sin)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(f)), 6)
    f = chebfun(ml.sin, ml.ml_horzcat(ml.ml_neg(2), 2), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(f)), 7)
    f = chebfun(ml.sin, ml.ml_horzcat(ml.ml_neg(2), 2), 1)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(f)), 8)
    x = chebfun('x')
    f = ml.ml_horzcat(x, ml.abs(x))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(f)), 9)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    pow = ml.ml_neg(1.64)
    f = chebfun((lambda dom=dom, pow=pow: (lambda x: ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), pow)))(), dom, 'exps', ml.ml_horzcat(pow, 0), 'splitting', 'on')
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(f)), 10)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.Inf)
    op = (lambda x: ml.ml_rdivide(ml.ml_sub(1, ml.exp(ml.ml_neg(ml.ml_power(x, 2)))), x))
    f = chebfun(op, dom)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(f)), 11)
    op = (lambda x: ml.ml_times(ml.ml_power(x, 2), ml.ml_sub(1, ml.exp(ml.ml_neg(ml.ml_power(x, 2))))))
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(2, 2))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(f)), 12)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_mtimes(ml.ml_neg(3), ml.pi))
    op = (lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_times(x, ml.exp(x)), ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), x)))
    f = chebfun(op, dom)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(f)), 13)
    return pass_
