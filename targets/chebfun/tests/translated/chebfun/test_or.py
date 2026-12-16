"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_or.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_or(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    f = chebfun(ml.sin)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isempty(ml.ml_or(f, chebfun()))) and ml.ml_bool(ml.isempty(ml.ml_or(chebfun(), f)))), 1)
    f = chebfun((lambda x: ml.sin(x)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0.5, 1), pref)
    g = chebfun((lambda x: ml.ml_mtimes(0, x)))
    h = ml.ml_or(f, g)
    ind = ml.find(ml.ml_eq(ml.ml_getfield(h, 'pointValues'), 0))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(ml.feval(h, x), 1))) and ml.ml_bool(ml.ml_eq(ml.numel(ind), 1)))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_get(ml.ml_getfield(h, 'domain', False), ind)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)))), 2)
    g = chebfun((lambda x: ml.exp(x)))
    h = ml.ml_or(f, g)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isequal(ml.ml_getfield(h, 'pointValues'), ml.ml_transpose(ml.ml_horzcat(1, 1)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.feval(h, x), 1)))), 3)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))), pref)
    g = chebfun((lambda x: ml.ml_horzcat(ml.ml_mtimes(0, x), ml.exp(x))), pref)
    h = ml.ml_or(f, g)
    h_exact = (lambda x: ml.ml_horzcat(ml.ml_or(ml.sin(x), ml.ml_mtimes(0, x)), ml.ml_add(ml.ml_mtimes(0, x), 1)))
    err = ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), 0)) and ml.ml_bool(ml.isequal(ml.ml_getfield(h, 'pointValues'), ml.ml_vertcat(ml.ml_horzcat(1, 1), ml.ml_horzcat(0, 1), ml.ml_horzcat(1, 1))))), 4)
    h = ml.ml_or(ml.ml_transpose(f), ml.ml_transpose(g))
    h_exact = (lambda x: ml.ml_transpose(ml.ml_horzcat(ml.ml_or(ml.sin(x), ml.ml_mtimes(0, x)), ml.ml_add(ml.ml_mtimes(0, x), 1))))
    err = ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), 0)) and ml.ml_bool(ml.isequal(ml.ml_getfield(h, 'pointValues'), ml.ml_vertcat(ml.ml_horzcat(1, 1), ml.ml_horzcat(0, 1), ml.ml_horzcat(1, 1))))), 5)
    try:
        f = chebfun((lambda x: ml.sin(x)))
        g = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.exp(x))))
        h = ml.ml_or(f, g)
        pass_ = ml.ml_set(pass_, ml.false, 6)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:or:dims'), 6)
    try:
        f = chebfun((lambda x: ml.sin(x)))
        g = chebfun((lambda x: ml.cos(x)), ml.ml_horzcat(ml.ml_neg(2), 7))
        h = ml.ml_or(f, g)
        pass_ = ml.ml_set(pass_, ml.false, 7)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:or:doms'), 7)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    op = (lambda dom=dom: (lambda x: ml.ml_rdivide(ml.sin(ml.ml_mtimes(30, x)), ml.ml_times(ml.ml_sub(x, ml.ml_get(dom, 1)), ml.ml_sub(x, ml.ml_get(dom, 2))))))()
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(1)), 'splitting', 'on')
    g = chebfun((lambda x: ml.ml_mtimes(0, x)), dom, 'splitting', 'on')
    h1 = ml.ml_or(f, f)
    h2 = ml.ml_or(f, g)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(dom), ml.rand(100, 1)), ml.ml_get(dom, 1))
    fval = ml.feval(h1, x)
    err = ml.ml_sub(fval, 1)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(err)), 8)
    r = ml.roots(f)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.ml_get(h1, r))), 9)
    fval = ml.feval(h2, x)
    err = ml.ml_sub(fval, 1)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(err)), 10)
    r = ml.roots(f)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.ml_get(h2, r))), 11)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), 0, ml.ml_mtimes(3, ml.pi))
    domCheck = ml.ml_horzcat(ml.ml_neg(1e6), ml.ml_mtimes(3, ml.pi))
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    op = (lambda x: ml.ml_add(5, ml.exp(ml.ml_power(x, 3))))
    opExact = (lambda op=op: (lambda x: ml.logical(ml.ml_get(op, x))))()
    f = chebfun(ml.ml_cell((op, 0)), dom)
    g = chebfun((lambda x: ml.ml_mtimes(0, x)), ml.ml_get(dom, ml.ml_horzcat(1, 3)))
    h = ml.logical(f)
    hVals = ml.feval(h, x)
    hExact = ml.ml_get(opExact, x)
    err = ml.ml_sub(hVals, hExact)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_not(ml.any(err))) and ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(h, 'pointValues'), ml.ml_transpose(ml.ml_horzcat(1, 1, 0)))))), 12)
    return pass_
