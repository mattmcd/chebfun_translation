"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_ne.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_ne(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    f = chebfun((lambda x: ml.sin(x)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    g = chebfun()
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isempty(ml.ml_ne(f, g))) and ml.ml_bool(ml.isempty(ml.ml_ne(g, f)))), 1)
    g = chebfun((lambda x: ml.ml_add(ml.ml_mtimes(0, x), ml.ml_mrdivide(ml.sqrt(2), 2))), pref)
    h = ml.ml_ne(f, g)
    ind = ml.find(ml.ml_eq(ml.ml_getfield(h, 'pointValues'), 0))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(ml.ml_getfield(h, 'domain', False), ind), ml.ml_mrdivide(ml.pi, 4))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), 2)
    f = chebfun((lambda x: ml.exp(x)), pref)
    g = chebfun((lambda x: ml.ml_add(ml.ml_mtimes(ml.ml_sub(ml.exp(0.5), ml.exp(ml.ml_neg(0.5))), ml.ml_add(x, 0.5)), ml.exp(ml.ml_neg(0.5)))), pref)
    h = ml.ml_ne(f, g)
    ind = ml.find(ml.ml_eq(ml.ml_getfield(h, 'pointValues'), 0))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(ml.ml_getfield(h, 'domain', False), ind), ml.ml_horzcat(ml.ml_neg(0.5), 0.5)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), 3)
    h = ml.ml_ne(f, f)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(h, 'funs')), 1)) and ml.ml_bool(ml.all(ml.ml_eq(ml.feval(h, x), 0)))), 4)
    h = ml.ml_ne(f, ml.ml_neg(f))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(h, 'funs')), 1)) and ml.ml_bool(ml.all(ml.ml_eq(ml.feval(h, x), 1)))), 5)
    f = chebfun((lambda x: ml.exp(x)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    g = chebfun((lambda x: ml.ml_add(ml.ml_mtimes(ml.ml_sub(ml.exp(0.5), ml.exp(ml.ml_neg(0.5))), ml.ml_add(x, 0.5)), ml.exp(ml.ml_neg(0.5)))), pref)
    h = ml.ml_ne(f, g)
    ind = ml.find(ml.ml_eq(ml.ml_getfield(h, 'pointValues'), 0))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(ml.ml_getfield(h, 'domain', False), ind), ml.ml_horzcat(ml.ml_neg(0.5), 0.5)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), 6)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    g = chebfun((lambda x: ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), x))), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    try:
        h = ml.ml_ne(f, g)
        pass_ = ml.ml_set(pass_, ml.false, 7)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:ne:array'), 7)
    try:
        h = ml.ml_ne(g, f)
        pass_ = ml.ml_set(pass_, ml.false, 8)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:ne:array'), 8)
    f = chebfun((lambda x: ml.ml_rdivide(ml.ml_neg(ml.sin(x)), ml.ml_add(x, 1))), 'exps', ml.ml_horzcat(ml.ml_neg(1), 0))
    g = ml.ml_ne(f, f)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.ml_get(ml.ml_getfield(g, 'pointValues', False), 1), 0)) and ml.ml_bool(ml.ml_not(ml.any(ml.feval(g, x))))), 9)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.Inf)
    domCheck = ml.ml_horzcat(ml.ml_neg(1e2), 1e2)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    op = (lambda x: ml.ml_times(ml.ml_power(x, 2), ml.ml_sub(1, ml.exp(ml.ml_neg(ml.ml_power(x, 2))))))
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(2, 2))
    g = ml.ml_ne(f, f)
    gVals = ml.feval(g, x)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(gVals)), 10)
    return pass_
