"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/unbndfun/test_mrdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')
unbndfun = LazySymbol('chebfun_target.translated.unbndfun._class', 'unbndfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_mrdivide(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    seedRNG(0)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_mtimes(3, ml.pi))
    domCheck = ml.ml_horzcat(ml.ml_neg(1e6), ml.ml_mtimes(3, ml.pi))
    seedRNG(6178)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    op = (lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_times(x, ml.exp(x)), ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), x)))
    A = unbndfun(op, ml.struct('domain', dom))
    B = 3
    X = ml.ml_mrdivide(A, B)
    opExact = (lambda x: ml.ml_horzcat(ml.ml_mrdivide(ml.exp(x), 3), ml.ml_mrdivide(ml.ml_times(x, ml.exp(x)), 3), ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), ml.ml_mtimes(3, x))))
    XVals = ml.feval(X, x)
    XExact = ml.ml_get(opExact, x)
    err = ml.ml_sub(XVals, XExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(1e1, ml.max(ml.ml_mtimes(ml.eps, ml.get(X, 'vscale'))))), 1)
    op = (lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_times(x, ml.exp(x)), ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), x)))
    A = unbndfun(op, ml.struct('domain', dom))
    B = ml.rand(3, 3)
    X = ml.ml_mrdivide(A, B)
    res = ml.ml_sub(ml.ml_mtimes(X, B), A)
    err = ml.feval(res, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(1e1, ml.max(ml.ml_mtimes(ml.eps, ml.get(X, 'vscale'))))), 2)
    return pass_
