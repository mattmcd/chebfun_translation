"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_any.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_any(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    f = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    pref = ml.ml_setfield(pref, 'splitting', 1)
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    hvsde = (lambda x: ml.ml_mtimes(0.5, ml.ml_add(ml.sign(x), 1)))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(chebfun())), 1)
    pass_ = ml.ml_set(pass_, ml.isempty(ml.any(chebfun(), 2)), 2)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.ml_mtimes(0, x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.any(f), ml.ml_horzcat(1, 0, 1)), 2)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.any(ml.ml_transpose(f), 2), ml.ml_transpose(ml.ml_horzcat(1, 0, 1))), 3)
    _nested_tmp = ml.ml_set(ml.ml_getfield_or_empty(f, 'pointValues'), ml.NaN, 3, 2)
    f = ml.ml_setfield(f, 'pointValues', _nested_tmp)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.any(f, 1), ml.ml_horzcat(1, 0, 1)), 4)
    f = chebfun((lambda hvsde=hvsde: (lambda x: ml.ml_horzcat(ml.ml_mtimes(0, x), ml.ml_get(hvsde, x), ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), x)))))(), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.any(f), ml.ml_horzcat(0, 1, 1)), 5)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.any(ml.ml_transpose(f), 2), ml.ml_transpose(ml.ml_horzcat(0, 1, 1))), 6)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.ml_mtimes(0, x), ml.exp(x))), pref)
    g = ml.any(f, 2)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_not(ml.ml_getfield(g, 'isTransposed'))) and ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(g, 'funs')), 1)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.feval(g, x), 1)))), 7)
    g = ml.any(ml.ml_transpose(f), 1)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_getfield(g, 'isTransposed')) and ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(g, 'funs')), 1)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.feval(g, x), 1)))), 8)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.ml_mtimes(0, x))), pref)
    g = ml.any(f, 2)
    ind = ml.find(ml.ml_eq(ml.ml_getfield(g, 'pointValues'), 0))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.ml_getfield(g, 'isTransposed'))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_get(ml.ml_getfield(g, 'domain', False), ind)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps))))) and ml.ml_bool(ml.isequal(ml.ml_getfield(g, 'pointValues'), ml.ml_transpose(ml.ml_horzcat(1, 0, 1)))))) and ml.ml_bool(ml.all(ml.ml_eq(ml.feval(g, x), 1)))), 9)
    g = ml.any(ml.ml_transpose(f), 1)
    ind = ml.find(ml.ml_eq(ml.ml_getfield(g, 'pointValues'), 0))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_getfield(g, 'isTransposed')) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_get(ml.ml_getfield(g, 'domain', False), ind)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps))))) and ml.ml_bool(ml.isequal(ml.ml_getfield(g, 'pointValues'), ml.ml_transpose(ml.ml_horzcat(1, 0, 1)))))) and ml.ml_bool(ml.all(ml.ml_eq(ml.feval(g, x), 1)))), 10)
    f = chebfun((lambda hvsde=hvsde: (lambda x: ml.ml_horzcat(ml.ml_get(hvsde, x), ml.ml_times(ml.sin(x), ml.ml_get(hvsde, x)))))(), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    g = ml.any(f, 2)
    g_exact = (lambda hvsde=hvsde: (lambda x: ml.any(ml.ml_horzcat(ml.ml_get(hvsde, x), ml.ml_times(ml.sin(x), ml.ml_get(hvsde, x))), 2)))()
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_not(ml.ml_getfield(g, 'isTransposed'))) and ml.ml_bool(ml.isequal(ml.ml_getfield(g, 'pointValues'), ml.ml_transpose(ml.ml_horzcat(0, 1, 1)))))) and ml.ml_bool(ml.all(ml.ml_eq(ml.feval(g, x), ml.ml_get(g_exact, x))))), 11)
    try:
        ml.any(f, 3)
        pass_ = ml.ml_set(pass_, ml.false, 12)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:any:dim'), 12)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    op = (lambda dom=dom: (lambda x: ml.ml_rdivide(ml.sin(ml.ml_mtimes(30, x)), ml.ml_times(ml.ml_sub(x, ml.ml_get(dom, 1)), ml.ml_sub(x, ml.ml_get(dom, 2))))))()
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(1)), 'splitting', 'on')
    h1 = ml.any(f, 1)
    h2 = ml.any(f, 2)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(dom), ml.rand(100, 1)), ml.ml_get(dom, 1))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.ml_sub(h1, 1)), 13)
    fval = ml.feval(h2, x)
    err = ml.ml_sub(fval, 1)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(err)), 14)
    dom = ml.ml_horzcat(1, ml.Inf)
    op = (lambda x: ml.ml_rdivide(1, ml.ml_power(x, 2)))
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(0, ml.ml_neg(2)))
    pass_ = ml.ml_set(pass_, ml.any(f), 15)
    g = chebfun((lambda x: ml.ml_mtimes(0, x)), dom)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(g)), 16)
    return pass_
