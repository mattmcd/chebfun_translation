"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_mean.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_mean(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    f = chebfun(ml.sin, pref)
    g = chebfun(ml.cos, pref)
    h = chebfun((lambda x: ml.ml_mtimes(0.5, ml.ml_add(ml.sin(x), ml.cos(x)))), pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(normest(ml.ml_sub(ml.mean(f, g), h)), ml.ml_mtimes(10, ml.eps)), 1)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))), pref)
    g = chebfun((lambda x: ml.ml_horzcat(ml.cos(x), ml.ml_mtimes(1j, ml.exp(x)))), pref)
    h = ml.ml_mtimes(0.5, ml.ml_add(f, g))
    pass_ = ml.ml_set(pass_, ml.ml_lt(normest(ml.ml_sub(ml.mean(f, g), h)), ml.ml_mtimes(10, ml.eps)), 2)
    f = chebfun(ml.sin, pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.mean(f)), ml.eps), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.mean(ml.ml_transpose(f))), ml.eps), 4)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), x)), pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.mean(f), ml.inf), ml.eps), 5)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.mean(ml.ml_transpose(f)), ml.inf), ml.eps), 6)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), x)), ml.ml_horzcat(0, 6), pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.mean(f), ml.ml_mrdivide(ml.sum(f), 6)), ml.inf), ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)), 7)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.mean(ml.ml_transpose(f)), ml.ml_mrdivide(ml.ml_transpose(ml.sum(f)), 6)), ml.inf), ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)), 8)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    op = (lambda dom=dom: (lambda x: ml.ml_rdivide(ml.sin(ml.ml_mtimes(100, x)), ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), 0.5), ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 2)), 0.5)))))()
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(ml.ml_neg(0.5), ml.ml_neg(0.5)), 'splitting', 'on')
    m = ml.mean(f)
    m_exact = ml.ml_neg(0.01273522016443600j)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(m, m_exact)), ml.ml_mtimes(ml.ml_mtimes(1e5, ml.eps), ml.abs(m_exact))), 9)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    op = (lambda dom=dom: (lambda x: ml.ml_rdivide(ml.sin(ml.ml_mtimes(100, x)), ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), 1.5), ml.ml_power(ml.ml_sub(ml.ml_get(dom, 2), x), 0.5)))))()
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(ml.ml_neg(1.5), ml.ml_neg(0.5)), 'splitting', 'on')
    m = ml.mean(f)
    pass_ = ml.ml_set(pass_, ml.isinf(m), 10)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    op = (lambda dom=dom: (lambda x: ml.ml_rdivide(ml.sin(ml.ml_mtimes(98, x)), ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), 1.5), ml.ml_power(ml.ml_sub(ml.ml_get(dom, 2), x), 1.5)))))()
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(ml.ml_neg(1.5), ml.ml_neg(1.5)), 'splitting', 'on')
    m = ml.mean(f)
    pass_ = ml.ml_set(pass_, ml.isnan(m), 11)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), 2, ml.Inf)
    op1 = (lambda x: ml.ml_times(ml.ml_power(x, 2), ml.exp(ml.ml_neg(ml.ml_power(x, 2)))))
    op2 = (lambda x: ml.ml_add(ml.ml_rdivide(ml.ml_sub(1, ml.exp(ml.ml_neg(ml.ml_power(x, 2)))), ml.ml_power(x, 2)), 2))
    f = chebfun(ml.ml_cell((op1, op2)), dom)
    M = ml.mean(f)
    pass_ = ml.ml_set(pass_, ml.isnan(M), 12)
    dom = ml.ml_horzcat(0, ml.Inf)
    op = (lambda x: ml.ml_add(0.75, ml.ml_rdivide(ml.sin(ml.ml_mtimes(10, x)), ml.exp(x))))
    f = chebfun(op, dom, 'splitting', 'on')
    M = ml.mean(f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(M, 0.75)), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', f))), 13)
    x = chebfun('x')
    f = ml.mean(ml.ml_horzcat(x, ml.ml_mtimes(3, x)), 2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.ml_mtimes(2, x))), ml.ml_mtimes(1e2, ml.eps)), 14)
    f = ml.mean(ml.ml_horzcat(x, ml.ml_mtimes(3, x)), 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(f, ml.mean(ml.ml_horzcat(x, ml.ml_mtimes(3, x))))), 0), 15)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.mean(x, 1), ml.mean(ml.ml_transpose(x), 2))), 0), 16)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.mean(ml.ml_ctranspose(x)), 0)), ml.ml_mtimes(1e2, ml.eps)), 17)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.mean(ml.ml_ctranspose(x), 1), ml.ml_ctranspose(x))), 0), 18)
    return pass_

def normest(f: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dom) if _a is not _UNSET])
    out = ml.ml_empty()
    seedRNG(6178)
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    else:
        x = ml.ml_sub(ml.ml_mtimes(ml.sum(dom), ml.rand(10, 1)), ml.ml_get(dom, 1))
    out = ml.norm(ml.feval(f, x), ml.inf)
    return out
