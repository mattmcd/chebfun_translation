"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_isequal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isequal(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    pref = ml.ml_setfield(pref, 'splitting', 1)
    f = chebfun()
    pass_ = ml.ml_set(pass_, ml.isequal(f, f), 1)
    f = chebfun((lambda x: ml.ml_times(ml.sin(x), ml.abs(ml.ml_sub(x, 0.1)))), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    pass_ = ml.ml_set(pass_, ml.isequal(f, f), 2)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(f, ml.ml_transpose(f))), 3)
    g = chebfun((lambda x: ml.sin(x)), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(f, g)), 4)
    g = chebfun((lambda x: ml.ml_horzcat(ml.ml_times(ml.sin(x), ml.abs(ml.ml_sub(x, 0.1))), ml.cos(x))), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(f, g)), 5)
    g = chebfun((lambda x: ml.ml_times(ml.sin(x), ml.abs(ml.ml_sub(x, 0.1)))), ml.ml_horzcat(ml.ml_add(ml.ml_neg(1), ml.eps), ml.ml_add(1, ml.eps)), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(f, g)), 6)
    g = chebfun((lambda x: ml.ml_add(ml.ml_times(ml.sin(x), ml.abs(ml.ml_sub(x, 0.1))), ml.eps)), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(f, g)), 7)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    pow = ml.ml_neg(1.64)
    f = chebfun((lambda dom=dom, pow=pow: (lambda x: ml.ml_times(ml.sin(ml.ml_mtimes(100, x)), ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), pow))))(), dom, 'exps', ml.ml_horzcat(pow, 0), 'splitting', 'on')
    g = chebfun((lambda dom=dom, pow=pow: (lambda x: ml.ml_times(ml.sin(ml.ml_mtimes(100, x)), ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), pow))))(), dom, 'exps', ml.ml_horzcat(pow, 0), 'splitting', 'off')
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(f, g)), 8)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.Inf)
    op = (lambda x: ml.ml_rdivide(ml.ml_sub(1, ml.exp(ml.ml_neg(ml.ml_power(x, 2)))), x))
    f = chebfun(op, dom)
    pass_ = ml.ml_set(pass_, ml.isequal(f, f), 7)
    op = (lambda x: ml.ml_times(ml.ml_power(x, 2), ml.ml_sub(1, ml.exp(ml.ml_neg(ml.ml_power(x, 2))))))
    g = chebfun(op, dom, 'exps', ml.ml_horzcat(2, 2))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(f, g)), 8)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isequal(g, f)), 9)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_mtimes(ml.ml_neg(3), ml.pi))
    op = (lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_times(x, ml.exp(x)), ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), x)))
    f = chebfun(op, dom)
    pass_ = ml.ml_set(pass_, ml.isequal(f, f), 10)
    return pass_
