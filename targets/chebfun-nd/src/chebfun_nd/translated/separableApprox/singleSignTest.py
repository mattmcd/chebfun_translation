"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/singleSignTest.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2eps = LazySymbol('chebfun_nd.translated.chebfun2eps', 'chebfun2eps')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def singleSignTest(F: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        out = ml.ml_empty()
        wzero = ml.ml_empty()
        tol = chebfun2eps()
        out = ml.false
        X = ml.ml_dispatch('sample', F)
        X = ml.ml_get(X, ml.ML_COLON)
        if ml.ml_bool(ml.all(ml.ml_ge(X, ml.ml_mtimes(ml.ml_neg(tol), ml.ml_getfield(F, 'vscale'))))):
            out = ml.true
        elif ml.ml_bool(ml.all(ml.ml_le(X, ml.ml_mtimes(tol, ml.ml_getfield(F, 'vscale'))))):
            out = ml.true
        wzero = ml.any(ml.ml_eq(X, 0))
        return ml.ml_return_n(_nargout, out, wzero)
