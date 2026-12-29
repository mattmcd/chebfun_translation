"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/private/singleSignTest.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3eps = LazySymbol('chebfun_nd.translated.chebfun3eps', 'chebfun3eps')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def singleSignTest(F: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        ss = ml.ml_empty()
        wzero = ml.ml_empty()
        ispos = ml.ml_empty()
        tol = ml.ml_mtimes(2, chebfun3eps())
        ss = ml.false
        ispos = ml.false
        X = ml.ml_dispatch('sample', F)
        X = ml.ml_get(X, ml.ML_COLON)
        if ml.ml_bool(ml.all(ml.ml_gt(X, ml.ml_mtimes(ml.ml_neg(tol), ml.ml_getfield(F, 'vscale'))))):
            ss = ml.true
            ispos = ml.true
        elif ml.ml_bool(ml.all(ml.ml_lt(X, ml.ml_mtimes(tol, ml.ml_getfield(F, 'vscale'))))):
            ss = ml.true
        wzero = ml.any(ml.ml_eq(X, 0))
        return ml.ml_return_n(_nargout, ss, wzero, ispos)
