"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_constructor_splitting.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_constructor_splitting(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(6178)
    tol = 1e9
    F1 = ml.sqrt
    f1 = chebfun(F1, ml.ml_horzcat(0, 1), pref, 'splitting', 'on', 'blowup', 'off')
    xx1 = ml.linspace(ml.ml_add(ml.ml_get(ml.ml_getfield(f1, 'domain', False), 1), ml.eps), ml.ml_sub(ml.ml_get(ml.ml_getfield(f1, 'domain', False), ml.ml_end(ml.ml_getfield(f1, 'domain', False), 0, 1)), ml.eps), 100)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f1, xx1), ml.feval(F1, xx1)), ml.inf), ml.ml_mtimes(tol, ml.max(ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', f1))))), 1)
    F2 = (lambda x: ml.sqrt(ml.ml_sub(1, x)))
    f2 = chebfun(F2, ml.ml_horzcat(0, 1), pref, 'splitting', 'on', 'blowup', 'off')
    xx2 = ml.linspace(ml.ml_add(ml.ml_get(ml.ml_getfield(f2, 'domain', False), 1), ml.eps), ml.ml_sub(ml.ml_get(ml.ml_getfield(f2, 'domain', False), ml.ml_end(ml.ml_getfield(f2, 'domain', False), 0, 1)), ml.eps), 100)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f2, xx2), ml.feval(F2, xx2)), ml.inf), ml.ml_mtimes(tol, ml.max(ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', f2))))), 2)
    F3 = (lambda x: ml.sqrt(ml.ml_sub(1, ml.ml_power(x, 2))))
    f3 = chebfun(F3, ml.ml_horzcat(ml.ml_neg(1), 1), pref, 'splitting', 'on', 'blowup', 'off')
    xx3 = ml.linspace(ml.ml_add(ml.ml_get(ml.ml_getfield(f3, 'domain', False), 1), ml.eps), ml.ml_sub(ml.ml_get(ml.ml_getfield(f3, 'domain', False), ml.ml_end(ml.ml_getfield(f3, 'domain', False), 0, 1)), ml.eps), 100)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f3, xx3), ml.feval(F3, xx3)), ml.inf), ml.ml_mtimes(tol, ml.max(ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', f3))))), 3)
    F4 = (lambda x: ml.ml_horzcat(ml.sin(x), ml.sign(x)))
    f4 = chebfun(F4, ml.ml_horzcat(ml.ml_neg(1), 1), pref, 'splitting', 'on', 'blowup', 'off')
    xx4 = ml.linspace(ml.ml_add(ml.ml_get(ml.ml_getfield(f4, 'domain', False), 1), ml.eps), ml.ml_sub(ml.ml_get(ml.ml_getfield(f4, 'domain', False), ml.ml_end(ml.ml_getfield(f4, 'domain', False), 0, 1)), ml.eps), 100)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(f4, 'domain'), ml.ml_horzcat(ml.ml_neg(1), 0, 1)), ml.inf), ml.ml_mtimes(10, ml.eps))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f4, xx4), ml.feval(F4, xx4)), ml.inf), ml.ml_mtimes(tol, ml.max(ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', f4))))))), 4)
    F5 = (lambda x: ml.ml_times(ml.ml_times(ml.sign(ml.ml_sub(x, 0.1)), ml.abs(ml.ml_add(x, 0.2))), ml.sin(ml.ml_mtimes(3, x))))
    f5 = chebfun(F5, ml.ml_horzcat(ml.ml_neg(1), 1), pref, 'splitting', 'on', 'blowup', 'off')
    xx5 = ml.linspace(ml.ml_add(ml.ml_get(ml.ml_getfield(f5, 'domain', False), 1), ml.eps), ml.ml_sub(ml.ml_get(ml.ml_getfield(f5, 'domain', False), ml.ml_end(ml.ml_getfield(f5, 'domain', False), 0, 1)), ml.eps), 100)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(f5, 'domain'), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.2), 0.1, 1)), ml.inf), ml.ml_mtimes(10, ml.eps))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f5, xx5), ml.feval(F5, xx5)), ml.inf), ml.ml_mtimes(tol, ml.max(ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', f5))))))), 5)
    f = chebfun((lambda x: ml.ml_gt(x, 0)), ml.ml_horzcat(ml.ml_neg(1), 1), 'splitting', 'on', pref)
    x = chebfun('x', ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    h = ml.ml_dispatch('heaviside', x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, h)), ml.ml_mtimes(10, ml.eps)), 6)
    f = chebfun(ml.ml_cell(((lambda x: ml.abs(ml.ml_sub(x, 0.25))), 0)), ml.ml_horzcat(0, 0.5, 1), 'splitting', 'on')
    xx1 = ml.ml_transpose(ml.linspace(ml.ml_add(0, ml.eps), ml.ml_sub(0.5, ml.eps), 20))
    err1 = ml.norm(ml.ml_sub(ml.feval(f, xx1), ml.abs(ml.ml_sub(xx1, 0.25))), ml.inf)
    xx2 = ml.ml_transpose(ml.linspace(ml.ml_add(0.5, ml.eps), ml.ml_sub(1, ml.eps), 20))
    err2 = ml.norm(ml.feval(f, xx2), ml.inf)
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(err1, err2), tol), 7)
    dom = ml.ml_horzcat(0, ml.Inf)
    domCheck = ml.ml_horzcat(0, 100)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    op = (lambda x: ml.ml_add(0.75, ml.ml_rdivide(ml.sin(ml.ml_mtimes(10, x)), ml.exp(x))))
    f = chebfun(op, dom, 'splitting', 'on')
    x = ml.sort(x)
    fVals = ml.feval(f, x)
    fExact = ml.ml_get(op, x)
    err = ml.ml_sub(fVals, fExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e6, ml.eps), ml.ml_dispatch('vscale', f))), 8)
    op = (lambda x: ml.tan(x))
    f = chebfun(op, ml.ml_horzcat(ml.ml_neg(4), 4), 'splitting', 'on', 'blowup', 1)
    dom = ml.ml_horzcat(ml.ml_neg(4), ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), ml.ml_mrdivide(ml.pi, 2), 4)
    x1 = ml.ml_add(ml.ml_mtimes(ml.diff(ml.ml_get(dom, ml.ml_colon(1, 2))), ml.rand(100, 1)), ml.ml_get(dom, 1))
    x2 = ml.ml_add(ml.ml_mtimes(ml.diff(ml.ml_get(dom, ml.ml_colon(2, 3))), ml.rand(100, 1)), ml.ml_get(dom, 2))
    x3 = ml.ml_add(ml.ml_mtimes(ml.diff(ml.ml_get(dom, ml.ml_colon(3, 4))), ml.rand(100, 1)), ml.ml_get(dom, 3))
    err1 = ml.ml_sub(ml.ml_get(op, x1), ml.ml_get(f, x1))
    err2 = ml.ml_sub(ml.ml_get(op, x2), ml.ml_get(f, x2))
    err3 = ml.ml_sub(ml.ml_get(op, x3), ml.ml_get(f, x3))
    err = ml.ml_vertcat(err1, err2, err3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e5, ml.eps), ml.ml_dispatch('vscale', f))), 9)
    op = (lambda x: ml.ml_times(ml.ml_add(ml.ml_rdivide(ml.sin(ml.ml_mtimes(100, x)), ml.exp(ml.ml_power(x, 2))), 1), ml.ml_power(x, 2)))
    dom = ml.ml_horzcat(ml.ml_neg(ml.inf), ml.inf)
    dom_test = ml.ml_horzcat(ml.ml_neg(200), 200)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(dom_test), ml.rand(100, 1)), ml.ml_get(dom_test, 1))
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(2, 2), 'splitting', 'on')
    vals = ml.ml_get(f, x)
    exact = ml.ml_get(op, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(vals, exact), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e5, ml.eps), ml.ml_dispatch('vscale', f))), 10)
    return pass_
