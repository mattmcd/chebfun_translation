"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_restrict.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_restrict(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    f = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    seedRNG(7681)
    xr = ml.ml_sub(ml.ml_mtimes(2, ml.rand(1000, 1)), 1)
    map = (lambda x, a, b: ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(b, a), 2), ml.ml_add(x, 1)), a))
    f = chebfun()
    fr = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(0.5), 0.5))
    pass_ = ml.ml_set(pass_, ml.isempty(fr), 1)
    f = chebfun((lambda x: x), ml.ml_empty(), pref)
    fr = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(0.5), 0.5))
    pass_ = ml.ml_set(pass_, ml.isequal(ml.ml_getfield(f, 'domain'), ml.ml_horzcat(ml.ml_neg(1), 1)), 2)
    f_exact = ml.sin
    f = chebfun(f_exact, ml.ml_empty(), pref)
    fr = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(1), 1))
    x = xr
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isequal(ml.ml_getfield(fr, 'domain'), ml.ml_horzcat(ml.ml_neg(1), 1))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(fr, x), ml.ml_get(f_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', fr)), ml.eps)))), 3)
    try:
        fr = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(2), 0.5))
        pass_ = ml.ml_set(pass_, ml.false, 4)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:restrict:subdom'), 4)
    try:
        fr = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(0.5), 2))
        pass_ = ml.ml_set(pass_, ml.false, 5)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:restrict:subdom'), 5)
    try:
        fr = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.25), 0.3, 0.1, 1))
        pass_ = ml.ml_set(pass_, ml.false, 6)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.true, 6)
    f_exact = (lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(25, ml.ml_power(ml.ml_sub(x, 0.1), 2)))))
    f = chebfun(f_exact, ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, test_restrict_one_function(f, f_exact, ml.ml_horzcat(ml.ml_neg(1), 0.5), map, xr), 7)
    pass_ = ml.ml_set(pass_, test_restrict_one_function(f, f_exact, ml.ml_horzcat(ml.ml_neg(0.2), 1), map, xr), 8)
    pass_ = ml.ml_set(pass_, test_restrict_one_function(f, f_exact, ml.ml_horzcat(ml.ml_neg(0.2), 0.5), map, xr), 9)
    pass_ = ml.ml_set(pass_, test_restrict_one_function(f, f_exact, ml.ml_horzcat(ml.ml_neg(0.35), 0.1, 0.2, 0.5), map, xr), 10)
    f_exact = (lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(25, ml.ml_power(ml.ml_sub(x, 0.1), 2)))))
    f = chebfun(f_exact, ml.ml_array(ml.ml_colon(ml.ml_neg(1), 1, 0.1)), pref)
    pass_ = ml.ml_set(pass_, test_restrict_one_function(f, f_exact, ml.ml_horzcat(ml.ml_neg(1), 0.5), map, xr), 11)
    pass_ = ml.ml_set(pass_, test_restrict_one_function(f, f_exact, ml.ml_horzcat(ml.ml_neg(0.2), 1), map, xr), 12)
    pass_ = ml.ml_set(pass_, test_restrict_one_function(f, f_exact, ml.ml_horzcat(ml.ml_neg(0.2), 0.5), map, xr), 13)
    pass_ = ml.ml_set(pass_, test_restrict_one_function(f, f_exact, ml.ml_horzcat(ml.ml_neg(0.35), 0.1, 0.2, 0.5), map, xr), 14)
    f_exact = (lambda x: ml.ml_horzcat(ml.sin(ml.ml_sub(x, 0.1)), ml.cos(ml.ml_add(x, 0.2)), ml.exp(x)))
    f = chebfun(f_exact, ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, test_restrict_one_function(f, f_exact, ml.ml_horzcat(ml.ml_neg(1), 0.5), map, xr), 15)
    pass_ = ml.ml_set(pass_, test_restrict_one_function(f, f_exact, ml.ml_horzcat(ml.ml_neg(0.2), 1), map, xr), 16)
    pass_ = ml.ml_set(pass_, test_restrict_one_function(f, f_exact, ml.ml_horzcat(ml.ml_neg(0.2), 0.5), map, xr), 17)
    pass_ = ml.ml_set(pass_, test_restrict_one_function(f, f_exact, ml.ml_horzcat(ml.ml_neg(0.35), 0.1, 0.2, 0.5), map, xr), 18)
    f_exact = (lambda x: ml.ml_horzcat(ml.sin(ml.ml_sub(x, 0.1)), ml.cos(ml.ml_add(x, 0.2)), ml.exp(x)))
    f = chebfun(f_exact, ml.ml_colon(ml.ml_neg(1), 1, 0.1), pref)
    pass_ = ml.ml_set(pass_, test_restrict_one_function(f, f_exact, ml.ml_horzcat(ml.ml_neg(1), 0.5), map, xr), 19)
    pass_ = ml.ml_set(pass_, test_restrict_one_function(f, f_exact, ml.ml_horzcat(ml.ml_neg(0.2), 1), map, xr), 20)
    pass_ = ml.ml_set(pass_, test_restrict_one_function(f, f_exact, ml.ml_horzcat(ml.ml_neg(0.2), 0.5), map, xr), 21)
    pass_ = ml.ml_set(pass_, test_restrict_one_function(f, f_exact, ml.ml_horzcat(ml.ml_neg(0.35), 0.1, 0.2, 0.5), map, xr), 22)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    domNew = ml.ml_horzcat(ml.ml_neg(2), 1, 3.5, 6.5, 7)
    pow = ml.ml_neg(0.5)
    op = (lambda dom=dom, pow=pow: (lambda x: ml.ml_times(ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), pow), ml.sin(ml.ml_mtimes(100, x))), ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 2)), pow))))()
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(pow, pow), 'splitting', 'on')
    pass_ = ml.ml_set(pass_, test_restrict_one_function(f, op, domNew, map, xr), 23)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), 1, ml.ml_mtimes(3, ml.pi))
    domRestrict = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_neg(1), ml.pi, ml.ml_mtimes(2, ml.pi))
    domCheck = ml.ml_horzcat(ml.ml_neg(100), 1, ml.ml_mtimes(2, ml.pi))
    x1 = ml.ml_add(ml.ml_mtimes(ml.diff(ml.ml_get(domCheck, ml.ml_colon(1, 2))), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    x2 = ml.ml_add(ml.ml_mtimes(ml.diff(ml.ml_get(domCheck, ml.ml_colon(2, 3))), ml.rand(100, 1)), ml.ml_get(domCheck, 2))
    op1 = (lambda x: ml.exp(x))
    op2 = (lambda x: ml.sin(ml.ml_mtimes(3, x)))
    f = chebfun(ml.ml_cell((op1, op2)), dom)
    g = ml.ml_dispatch('restrict', f, domRestrict)
    g1Vals = ml.feval(g, x1)
    g2Vals = ml.feval(g, x2)
    g1Exact = ml.ml_get(op1, x1)
    g2Exact = ml.ml_get(op2, x2)
    err1 = ml.ml_sub(g1Vals, g1Exact)
    err2 = ml.ml_sub(g2Vals, g2Exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_vertcat(err1, err2), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.get(g, 'vscale'))), 24)
    f = chebfun((lambda x: ml.abs(ml.ml_add(x, 0.04))), ml.ml_horzcat(ml.ml_neg(1), 0.04, 1), 'splitting', 'on')
    f = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(0.04), 0.04))
    g = chebfun((lambda x: ml.abs(ml.ml_add(x, 0.04))), ml.ml_horzcat(ml.ml_neg(0.04), 0.04), 'splitting', 'on')
    err = ml.norm(ml.ml_sub(f, g), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(10, ml.eps)), 25)
    f = chebfun((lambda x: ml.ml_sub(ml.ml_mtimes(4, ml.ml_power(x, 2)), 2)), ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.Inf))
    g = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(1), 1))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, 1), ml.ml_get(g, 1))), ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', f))), 26)
    f = chebfun((lambda t: ml.ml_rdivide(ml.ml_power(t, 0.5), ml.exp(t))), ml.ml_horzcat(0, ml.inf), 'exps', ml.ml_horzcat(0.5, 0))
    g = f
    f = ml.ml_set(f, ml.ml_get(f, 1), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g), ml.inf), ml.ml_mtimes(1e2, ml.eps)), 27)
    f = chebfun((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), ml.ml_horzcat(1, 2), 'trig')
    g = ml.ml_dispatch('restrict', f, domain(f))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.ml_dispatch('isPeriodicTech', g)), 28)
    g = ml.ml_dispatch('restrict', f, ml.ml_horzcat(1.5, 1.6))
    h = chebfun((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), ml.ml_horzcat(1.5, 1.6))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, h), ml.inf), 1e-12), 29)
    return pass_

def test_restrict_one_function(f: Any = _UNSET, f_exact: Any = _UNSET, dom: Any = _UNSET, map: Any = _UNSET, xr: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    fr = ml.ml_dispatch('restrict', f, dom)
    x = ml.ml_get(map, xr, ml.ml_get(dom, 1), ml.ml_get(dom, ml.ml_end(dom, 0, 1)))
    err = ml.norm(ml.ml_sub(ml.feval(fr, x), ml.ml_get(f_exact, x)), ml.inf)
    pass_ = (ml.ml_bool(ml.all(ml.ismember(dom, ml.ml_getfield(fr, 'domain')))) and ml.ml_bool(ml.all(ml.ml_lt(ml.ml_get(err, ml.ML_COLON), ml.ml_mtimes(ml.ml_mtimes(1e5, ml.ml_dispatch('vscale', fr)), ml.eps)))))
    return pass_
