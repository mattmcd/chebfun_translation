"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/unbndfun/test_mldivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
unbndfun = LazySymbol('chebfun_target.translated.unbndfun._class', 'unbndfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_mldivide(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_mtimes(3, ml.pi))
    domCheck = ml.ml_horzcat(ml.ml_neg(1e6), ml.ml_mtimes(3, ml.pi))
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    opA = (lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_times(x, ml.exp(x)), ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), x)))
    A = unbndfun(opA, ml.struct('domain', dom))
    opB = (lambda x: ml.ml_horzcat(ml.ml_times(ml.ml_add(ml.ml_mtimes(2, x), 1), ml.exp(x)), ml.exp(x), ml.ml_rdivide(ml.ml_mtimes(2, ml.ml_sub(1, ml.exp(x))), x)))
    B = unbndfun(opB, ml.struct('domain', dom))
    X = ml.ml_mldivide(A, B)
    res = ml.ml_sub(ml.ml_mtimes(A, X), B)
    err = ml.feval(res, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(1e1, ml.max(ml.ml_horzcat(ml.ml_mtimes(ml.eps, ml.get(A, 'vscale')), ml.ml_mtimes(ml.eps, ml.get(B, 'vscale')))))), 1)
    return pass_
