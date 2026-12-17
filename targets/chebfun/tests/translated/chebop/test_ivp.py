"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_ivp.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_ivp(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    A = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tol = 1e-10
    d = ml.ml_horzcat(ml.ml_neg(1), 1)
    x = chebfun((lambda x: x), d)
    A = chebop((lambda x, u: ml.ml_sub(ml.diff(u), u)), d)
    A = ml.ml_setfield(A, 'lbc', ml.ml_sub(ml.exp(ml.ml_neg(1)), 1))
    u = ml.ml_mldivide(A, ml.ml_sub(1, x), pref)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(u, ml.ml_add(ml.exp(x), x))), 1)
    pass_ = ml.ml_lt(err, tol)
    return pass_
