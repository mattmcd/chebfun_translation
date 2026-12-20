"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_isnan.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isnan(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    f = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isnan(chebfun())), 1)
    f = chebfun((lambda x: ml.sin(x)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isnan(f)), 2)
    g = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isnan(g)), 3)
    _nested_tmp = ml.ml_set(ml.ml_getfield_or_empty(f, 'pointValues'), ml.NaN, 2, 1)
    f = ml.ml_setfield(f, 'pointValues', _nested_tmp)
    pass_ = ml.ml_set(pass_, ml.isnan(f), 4)
    nanfun = chebtech2(ml.NaN)
    _nested_tmp = ml.ml_setfield(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 2), 'onefun', nanfun)
    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'funs'), _nested_tmp, 2)
    f = ml.ml_setfield(f, 'funs', _nested_tmp)
    pass_ = ml.ml_set(pass_, ml.isnan(f), 5)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    pow = ml.ml_neg(1.64)
    f = chebfun((lambda dom=dom, pow=pow: (lambda x: ml.ml_times(ml.sin(ml.ml_mtimes(100, x)), ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), pow))))(), dom, 'exps', ml.ml_horzcat(pow, 0), 'splitting', 'on')
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isnan(f)), 6)
    dom = ml.ml_horzcat(0, ml.Inf)
    op = (lambda x: ml.ml_add(0.75, ml.ml_rdivide(ml.sin(ml.ml_mtimes(10, x)), ml.exp(x))))
    f = chebfun(op, dom, 'splitting', 'on')
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isnan(f)), 7)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_mtimes(ml.ml_neg(3), ml.pi))
    op = (lambda dom=dom: (lambda x: ml.ml_rdivide(ml.ml_times(x, ml.ml_add(5, ml.exp(ml.ml_power(x, 3)))), ml.ml_sub(ml.ml_get(dom, 2), x))))()
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(0, ml.ml_neg(1)))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isnan(f)), 8)
    return pass_
