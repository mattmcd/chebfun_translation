"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_iszero.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_iszero(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    f = chebfun(0, pref)
    pass_ = ml.ml_set(pass_, ml.ml_dispatch('iszero', f), 1)
    f = chebfun(ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.ml_dispatch('iszero', f), 2)
    f = chebfun(2, pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.ml_dispatch('iszero', f)), 3)
    f = chebfun(0, ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    pass_ = ml.ml_set(pass_, ml.ml_dispatch('iszero', f), 4)
    f = chebfun(ml.ml_empty(), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    pass_ = ml.ml_set(pass_, ml.ml_dispatch('iszero', f), 5)
    f = chebfun(ml.ml_cell((0, 1)), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.ml_dispatch('iszero', f)), 6)
    f = chebfun(ml.ml_cell((1, 0)), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.ml_dispatch('iszero', f)), 7)
    f = chebfun(ml.ml_horzcat(0, 0), pref)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_dispatch('iszero', f)), 8)
    f = chebfun(ml.ml_horzcat(0, 1), pref)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_dispatch('iszero', f), ml.ml_horzcat(1, 0))), 9)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    pow = ml.ml_neg(1.64)
    f = chebfun((lambda dom=dom, pow=pow: (lambda x: ml.ml_times(ml.sin(ml.ml_mtimes(100, x)), ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), pow))))(), dom, 'exps', ml.ml_horzcat(pow, 0), 'splitting', 'on')
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.ml_dispatch('iszero', f)), 10)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.Inf)
    op = (lambda x: ml.ml_times(ml.ml_power(x, 2), ml.ml_sub(1, ml.exp(ml.ml_neg(ml.ml_power(x, 2))))))
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(2, 2))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.ml_dispatch('iszero', f)), 11)
    dom = ml.ml_horzcat(0, ml.Inf)
    op = (lambda x: ml.ml_add(0.75, ml.ml_rdivide(ml.sin(ml.ml_mtimes(10, x)), ml.exp(x))))
    f = chebfun(op, dom, 'splitting', 'on')
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.ml_dispatch('iszero', f)), 12)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_mtimes(ml.ml_neg(3), ml.pi))
    op = (lambda dom=dom: (lambda x: ml.ml_rdivide(ml.ml_times(x, ml.ml_add(5, ml.exp(ml.ml_power(x, 3)))), ml.ml_sub(ml.ml_get(dom, 2), x))))()
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(0, ml.ml_neg(1)))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.ml_dispatch('iszero', f)), 13)
    f = chebfun((lambda x: ml.ml_mtimes(0, x)), dom)
    pass_ = ml.ml_set(pass_, ml.ml_dispatch('iszero', f), 14)
    return pass_
