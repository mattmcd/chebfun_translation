"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_not.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_not(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    f = chebfun((lambda x: ml.sin(ml.ml_mtimes(2, x))), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    g = ml.ml_not(f)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isequal(ml.ml_getfield(g, 'pointValues'), ml.ml_transpose(ml.ml_horzcat(0, 1, 0)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.feval(g, x), 0)))), 1)
    f = chebfun((lambda x: ml.exp(x)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0.5, 1), pref)
    g = ml.ml_not(f)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(g, 'pointValues'), 0))) and ml.ml_bool(ml.all(ml.ml_eq(ml.feval(g, x), 0)))), 2)
    f = chebfun((lambda x: ml.ml_mtimes(0, x)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0.5, 1), pref)
    g = ml.ml_not(f)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(g, 'pointValues'), 1))) and ml.ml_bool(ml.all(ml.ml_eq(ml.feval(g, x), 1)))), 3)
    f = chebfun((lambda x: ml.ml_add(ml.ml_mtimes(0, x), 1)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0.5, 1), pref)
    g = ml.ml_not(f)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(g, 'pointValues'), 0))) and ml.ml_bool(ml.all(ml.ml_eq(ml.feval(g, x), 0)))), 4)
    f = chebfun((lambda x: ml.ml_times(ml.exp(ml.ml_mtimes(1j, x)), ml.sin(x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0.5, 1), pref)
    g = ml.ml_not(f)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isequal(ml.ml_getfield(g, 'pointValues'), ml.ml_transpose(ml.ml_horzcat(0, 0, 1, 0, 0)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.feval(g, x), 0)))), 5)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0.5, 1), pref)
    g = ml.ml_not(f)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isequal(ml.ml_getfield(g, 'pointValues'), ml.ml_transpose(ml.ml_vertcat(ml.ml_horzcat(0, 0, 1, 0, 0), ml.ml_horzcat(0, 0, 0, 0, 0))))) and ml.ml_bool(ml.all(ml.all(ml.ml_eq(ml.feval(g, x), 0))))), 6)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    op = (lambda dom=dom: (lambda x: ml.ml_rdivide(ml.sin(ml.ml_mtimes(30, x)), ml.ml_times(ml.ml_sub(x, ml.ml_get(dom, 1)), ml.ml_sub(x, ml.ml_get(dom, 2))))))()
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(1)), 'splitting', 'on')
    h = ml.ml_not(f)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(dom), ml.rand(100, 1)), ml.ml_get(dom, 1))
    fval = ml.feval(h, x)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(fval)), 7)
    r = ml.roots(f)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.ml_sub(ml.ml_get(h, r), 1))), 8)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), 0, ml.ml_mtimes(3, ml.pi))
    domCheck = ml.ml_horzcat(ml.ml_neg(1e6), ml.ml_mtimes(3, ml.pi))
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    op = (lambda x: ml.ml_add(ml.ml_neg(0.5), ml.exp(ml.ml_power(x, 3))))
    opExact = (lambda op=op: (lambda x: ml.ml_not(ml.ml_get(op, x))))()
    f = chebfun(ml.ml_cell((op, 0)), dom)
    g = ml.ml_not(f)
    gVals = ml.feval(g, x)
    gExact = ml.ml_get(opExact, x)
    err = ml.ml_sub(gVals, gExact)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_not(ml.any(err))) and ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(g, 'pointValues'), ml.ml_transpose(ml.ml_horzcat(0, 1, 0, 1)))))), 9)
    return pass_
