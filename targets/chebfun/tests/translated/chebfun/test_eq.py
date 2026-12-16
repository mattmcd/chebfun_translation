"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_eq.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_eq(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    f = chebfun((lambda x: ml.sin(x)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    g = chebfun()
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isempty(ml.ml_eq(f, g))) and ml.ml_bool(ml.isempty(ml.ml_eq(g, f)))), 1)
    g = chebfun((lambda x: ml.ml_add(ml.ml_mtimes(0, x), ml.ml_mrdivide(ml.sqrt(2), 2))), pref)
    h = ml.ml_eq(f, g)
    ind = ml.find(ml.ml_eq(ml.ml_getfield(h, 'pointValues'), 1))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(ml.ml_getfield(h, 'domain', False), ind), ml.ml_mrdivide(ml.pi, 4))), ml.ml_mtimes(10, ml.eps)), 2)
    f = chebfun((lambda x: ml.exp(x)), pref)
    g = chebfun((lambda x: ml.ml_add(ml.ml_mtimes(ml.ml_sub(ml.exp(0.5), ml.exp(ml.ml_neg(0.5))), ml.ml_add(x, 0.5)), ml.exp(ml.ml_neg(0.5)))), pref)
    h = ml.ml_eq(f, g)
    ind = ml.find(ml.ml_eq(ml.ml_getfield(h, 'pointValues'), 1))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(ml.ml_getfield(h, 'domain', False), ind), ml.ml_horzcat(ml.ml_neg(0.5), 0.5)), ml.inf), ml.ml_mtimes(10, ml.eps)), 3)
    h = ml.ml_eq(f, f)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(h, 'funs')), 1)) and ml.ml_bool(ml.all(ml.ml_eq(ml.feval(h, x), 1)))), 4)
    h = ml.ml_eq(f, ml.ml_neg(f))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(h, 'funs')), 1)) and ml.ml_bool(ml.all(ml.ml_eq(ml.feval(h, x), 0)))), 5)
    f = chebfun((lambda x: ml.exp(x)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    g = chebfun((lambda x: ml.ml_add(ml.ml_mtimes(ml.ml_sub(ml.exp(0.5), ml.exp(ml.ml_neg(0.5))), ml.ml_add(x, 0.5)), ml.exp(ml.ml_neg(0.5)))), pref)
    h = ml.ml_eq(f, g)
    ind = ml.find(ml.ml_eq(ml.ml_getfield(h, 'pointValues'), 1))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(ml.ml_getfield(h, 'domain', False), ind), ml.ml_horzcat(ml.ml_neg(0.5), 0.5)), ml.inf), ml.ml_mtimes(10, ml.eps)), 6)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    g = chebfun((lambda x: ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), x))), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    try:
        h = ml.ml_eq(f, g)
        pass_ = ml.ml_set(pass_, ml.false, 7)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:eq:array'), 7)
    try:
        h = ml.ml_eq(g, f)
        pass_ = ml.ml_set(pass_, ml.false, 8)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:eq:array'), 8)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(dom), ml.rand(100, 1)), ml.ml_get(dom, 1))
    f = chebfun((lambda dom=dom: (lambda x: ml.ml_rdivide(ml.cos(ml.ml_mtimes(10, x)), ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), 0.6))))(), dom, 'exps', ml.ml_horzcat(ml.ml_neg(0.6), 0))
    h = ml.ml_eq(f, f)
    hVals = ml.feval(h, x)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.ml_sub(hVals, 1))), 8)
    return pass_
