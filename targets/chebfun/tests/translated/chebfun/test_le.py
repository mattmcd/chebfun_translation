"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_le.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_le(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    hvsde = (lambda x: ml.ml_mtimes(0.5, ml.ml_add(ml.sign(x), 1)))
    f = chebfun((lambda x: ml.sin(x)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    g = chebfun()
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isempty(ml.ml_le(f, g))) and ml.ml_bool(ml.isempty(ml.ml_le(g, f)))), 1)
    g = chebfun((lambda x: ml.ml_add(ml.ml_mtimes(0, x), ml.ml_mrdivide(ml.sqrt(2), 2))), pref)
    h = ml.ml_le(f, g)
    ind = ml.find(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_getfield(h, 'domain'), ml.ml_mrdivide(ml.pi, 4))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(ind))) and ml.ml_bool(ml.ml_eq(ml.ml_get(ml.ml_getfield(h, 'pointValues', False), ind), 1)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.ml_sub(ml.feval(h, x), ml.ml_get(hvsde, ml.ml_sub(ml.ml_mrdivide(ml.sqrt(2), 2), ml.sin(x)))), 0)))), 2)
    f = chebfun((lambda x: ml.exp(x)), pref)
    g_op = (lambda x: ml.ml_add(ml.ml_mtimes(ml.ml_sub(ml.exp(0.5), ml.exp(ml.ml_neg(0.5))), ml.ml_add(x, 0.5)), ml.exp(ml.ml_neg(0.5))))
    g = chebfun(g_op, pref)
    h = ml.ml_le(f, g)
    ind1 = ml.find(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_getfield(h, 'domain'), 0.5)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)))
    ind2 = ml.find(ml.ml_lt(ml.abs(ml.ml_add(ml.ml_getfield(h, 'domain'), 0.5)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(ind1))) and ml.ml_bool(ml.ml_eq(ml.ml_get(ml.ml_getfield(h, 'pointValues', False), ind1), 1)))) and ml.ml_bool(ml.ml_not(ml.isempty(ind2))))) and ml.ml_bool(ml.ml_eq(ml.ml_get(ml.ml_getfield(h, 'pointValues', False), ind2), 1)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.ml_sub(ml.feval(h, x), ml.ml_get(hvsde, ml.ml_sub(ml.ml_get(g_op, x), ml.exp(x)))), 0)))), 3)
    h = ml.ml_le(f, f)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(h, 'funs')), 1)) and ml.ml_bool(ml.all(ml.ml_eq(ml.feval(h, x), 1)))), 4)
    h = ml.ml_le(f, ml.ml_neg(f))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(h, 'funs')), 1)) and ml.ml_bool(ml.all(ml.ml_eq(ml.feval(h, x), 0)))), 5)
    f = chebfun((lambda x: ml.exp(x)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    h = ml.ml_le(f, g)
    ind1 = ml.find(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_getfield(h, 'domain'), 0.5)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)))
    ind2 = ml.find(ml.ml_lt(ml.abs(ml.ml_add(ml.ml_getfield(h, 'domain'), 0.5)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(ind1))) and ml.ml_bool(ml.ml_eq(ml.ml_get(ml.ml_getfield(h, 'pointValues', False), ind1), 1)))) and ml.ml_bool(ml.ml_not(ml.isempty(ind2))))) and ml.ml_bool(ml.ml_eq(ml.ml_get(ml.ml_getfield(h, 'pointValues', False), ind2), 1)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.ml_sub(ml.feval(h, x), ml.ml_get(hvsde, ml.ml_sub(ml.ml_get(g_op, x), ml.exp(x)))), 0)))), 6)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    g = chebfun((lambda x: ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), x))), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    try:
        h = ml.ml_le(f, g)
        pass_ = ml.ml_set(pass_, ml.false, 7)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:le:array'), 7)
    try:
        h = ml.ml_le(g, f)
        pass_ = ml.ml_set(pass_, ml.false, 8)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:le:array'), 8)
    f = chebfun((lambda x: ml.ml_rdivide(ml.ml_neg(ml.sin(x)), ml.ml_add(x, 1))), 'exps', ml.ml_horzcat(ml.ml_neg(1), 0))
    g = chebfun((lambda x: ml.ml_mtimes(x, 0)))
    h = ml.ml_le(f, g)
    h_vals = ml.feval(h, x)
    h_exact = ml.ml_get(hvsde, x)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.ml_get(ml.ml_getfield(h, 'pointValues', False), 1), 0)) and ml.ml_bool(ml.all(ml.ml_eq(ml.abs(ml.ml_sub(h_vals, h_exact)), 0)))), 9)
    dom = ml.ml_horzcat(ml.ml_neg(1), ml.Inf)
    domCheck = ml.ml_horzcat(ml.ml_neg(1), 1e2)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    opf = (lambda x: ml.ml_sub(ml.exp(ml.ml_neg(x)), 1))
    opg = (lambda x: ml.ml_times(x, ml.exp(ml.ml_neg(x))))
    oph = (lambda opf=opf, opg=opg: (lambda x: ml.ml_le(ml.ml_get(opf, x), ml.ml_get(opg, x))))()
    f = chebfun(opf, dom)
    g = chebfun(opg, dom)
    h = ml.ml_le(f, g)
    hVals = ml.feval(h, x)
    hExact = ml.ml_get(oph, x)
    err = ml.ml_sub(hVals, hExact)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_not(ml.any(err))) and ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(h, 'pointValues'), ml.ml_transpose(ml.ml_horzcat(0, 1, 1)))))), 10)
    return pass_
