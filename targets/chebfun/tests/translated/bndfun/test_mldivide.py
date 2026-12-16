"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/bndfun/test_mldivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_mldivide(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(10, ml.eps)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    seedRNG(6178)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(dom), ml.rand(100, 1)), ml.ml_get(dom, 1))
    f = bndfun((lambda x: ml.sin(x)), ml.struct('domain', dom), pref)
    g = ml.ml_mldivide(f, f)
    err = ml.ml_sub(f, ml.ml_mtimes(g, f))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(g, 1)), tol), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.abs(ml.feval(err, x))), tol), 2)
    f = bndfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))), ml.struct('domain', dom), pref)
    g = bndfun((lambda x: ml.sin(ml.ml_add(x, ml.ml_mrdivide(ml.pi, 4)))), ml.struct('domain', dom), pref)
    h = ml.ml_mldivide(f, g)
    err = ml.ml_sub(g, ml.ml_mtimes(f, h))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.abs(ml.ml_sub(h, ml.ml_vertcat(ml.ml_mrdivide(1, ml.sqrt(2)), ml.ml_mrdivide(1, ml.sqrt(2)))))), tol), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.abs(ml.feval(err, x))), tol), 4)
    f = bndfun((lambda x: ml.ml_horzcat(ml.ones(ml.size(x)), x, ml.ml_power(x, 2), ml.ml_power(x, 3))), ml.struct('domain', dom), pref)
    g = bndfun((lambda x: ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_power(x, 4), ml.ml_power(x, 3)), x), 1)), ml.struct('domain', dom), pref)
    x = ml.ml_mldivide(f, g)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.abs(ml.ml_sub(x, ml.ml_vertcat(ml.ml_mrdivide(2469, 70), ml.ml_mrdivide(ml.ml_neg(163), 7), ml.ml_mrdivide(ml.ml_neg(141), 7), 11)))), ml.ml_mtimes(1000, tol)), 5)
    try:
        f = bndfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.struct('domain', dom), pref)
        ml.ml_mldivide(f, 2)
        pass_ = ml.ml_set(pass_, 0, 6)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:BNDFUN:mldivide:bndfunMldivideUnknown'), 6)
    return pass_
