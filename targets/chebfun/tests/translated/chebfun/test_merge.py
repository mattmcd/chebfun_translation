"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_merge.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_merge(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    pref2 = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(6178)
    pref2 = pref
    pref2 = ml.ml_setfield(pref2, 'splitting', 1)
    f = chebfun((lambda x: ml.ml_power(x, 2)), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref2)
    g = ml.ml_dispatch('merge', f)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(ml.ml_getfield(g, 'funs')), 1)), 1)
    xx = ml.linspace(ml.ml_neg(1), 1, 100)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, xx), ml.feval(g, xx)), 'inf'), ml.ml_mtimes(10, ml.eps)), 2)
    pref2 = pref
    pref2 = ml.ml_setfield(pref2, 'splitting', 1)
    f = chebfun((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(10, ml.pi), x))), ml.ml_array(ml.ml_colon(ml.ml_neg(1), 2, 0.5)), pref2)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'merge', f, ml.ml_horzcat(2, ml.ml_colon(4, 6)))
    g = _out_0
    mergedPts = _out_1
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(ml.ml_getfield(g, 'funs')), ml.ml_horzcat(1, 2))), 3)
    xx = ml.linspace(ml.ml_neg(1), 2, 100)
    err = ml.norm(ml.ml_sub(ml.feval(f, xx), ml.feval(g, xx)), 'inf')
    tol = ml.ml_mtimes(1e2, ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 4)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(mergedPts, ml.ml_horzcat(2, ml.ml_colon(4, 6)))), 5)
    h = chebfun((lambda x: ml.ml_add(ml.sin(x), ml.abs(ml.ml_sub(x, 0.5)))), ml.ml_horzcat(ml.ml_neg(1), 0, 1), 'splitting', 'on')
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'merge', h)
    p = _out_0
    mergedPts = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(p, 'funs')), 2)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(p, 'domain'), ml.ml_horzcat(ml.ml_neg(1), 0.5, 1)), ml.inf), ml.ml_mtimes(10, ml.eps)))), 6)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h, xx), ml.feval(p, xx)), 'inf'), ml.ml_mtimes(10, ml.eps)), 7)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(mergedPts, 2)), 8)
    f = chebfun((lambda x: ml.ml_horzcat(x, ml.ml_power(x, 2))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.1), ml.ml_add(ml.ml_neg(0.1), ml.eps), 0, 1))
    g = ml.ml_dispatch('merge', f)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(g, 'domain')), 2)) and ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(g, 'domain'), ml.ml_horzcat(ml.ml_neg(1), 1))))), 9)
    f = chebfun((lambda x: x), ml.ml_horzcat(ml.ml_neg(1), 0, 1))
    g = ml.ml_dispatch('merge', ml.ml_transpose(f))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isequal(ml.ml_getfield(g, 'domain'), ml.ml_horzcat(ml.ml_neg(1), 1))) and ml.ml_bool(ml.ml_getfield(g, 'isTransposed'))), 10)
    f = chebfun((lambda x: ml.abs(x)), ml.ml_horzcat(ml.ml_neg(1), 0, 1))
    g = ml.ml_dispatch('merge', ml.ml_transpose(f))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isequal(ml.ml_getfield(g, 'domain'), ml.ml_horzcat(ml.ml_neg(1), 0, 1))) and ml.ml_bool(ml.ml_getfield(g, 'isTransposed'))), 11)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    pow1 = ml.ml_neg(1)
    pow2 = ml.ml_neg(1)
    op = (lambda dom=dom, pow1=pow1, pow2=pow2: (lambda x: ml.ml_times(ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), pow1), ml.sin(ml.ml_mtimes(10, x))), ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 2)), pow2))))()
    pref = chebfunpref()
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(1)))
    g = ml.ml_dispatch('addBreaksAtRoots', f)
    h = ml.ml_dispatch('merge', g)
    domCheck = ml.ml_horzcat(ml.ml_add(ml.ml_get(dom, 1), 0.1), ml.ml_sub(ml.ml_get(dom, 2), 0.1))
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    vals_h = ml.feval(h, x)
    vals_exact = ml.feval(op, x)
    err = ml.ml_sub(vals_h, vals_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(2e4, ml.get(h, 'vscale')), ml.eps)), 12)
    dom = ml.ml_horzcat(ml.ml_colon(0, 100, 10), ml.Inf)
    domCheck = ml.ml_horzcat(0, 100)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    op = (lambda x: ml.ml_add(0.75, ml.ml_rdivide(ml.sin(ml.ml_mtimes(10, x)), ml.exp(x))))
    f = chebfun(op, dom, 'splitting', 'on')
    g = ml.ml_dispatch('merge', f)
    gVals = ml.feval(g, x)
    gExact = ml.ml_get(op, x)
    err = ml.norm(ml.ml_sub(gVals, gExact), ml.inf)
    tol = ml.ml_mtimes(ml.ml_mtimes(1e3, ml.eps), ml.ml_dispatch('vscale', f))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 13)
    g = chebfun((lambda x: ml.ml_add(ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(25, ml.ml_power(x, 2)))), ml.ml_mtimes(1e-14, ml.sign(x)))), ml.ml_horzcat(ml.ml_neg(1), 0, 1))
    mg = ml.ml_dispatch('merge', g)
    h = chebfun((lambda x: ml.ml_mtimes(100, ml.ml_add(ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(25, ml.ml_power(x, 2)))), ml.ml_mtimes(1e-14, ml.sign(x))))), ml.ml_horzcat(ml.ml_neg(1), 0, 1))
    mh = ml.ml_dispatch('merge', h)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.numel(ml.ml_getfield(mg, 'funs')), ml.numel(ml.ml_getfield(mh, 'funs'))), 14)
    return pass_
