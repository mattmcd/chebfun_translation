"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_firstOrderIntegralEqn.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_firstOrderIntegralEqn(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    L = ml.ml_empty()
    d = ml.ml_horzcat(0, 5)
    L = chebop((lambda u: ml.ml_add(ml.ml_add(ml.diff(u), ml.ml_mtimes(2, u)), ml.ml_mtimes(5, ml.cumsum(u)))), d)
    L = ml.ml_setfield(L, 'lbc', 0)
    u1 = ml.ml_mldivide(L, 1)
    L = ml.ml_setfield(L, 'lbc', ml.ml_empty())
    L = ml.ml_setfield(L, 'bc', (lambda x, u: ml.ml_get(u, 0)))
    u2 = ml.ml_mldivide(L, 1)
    pass_ = ml.ml_eq(ml.norm(ml.ml_sub(u1, u2)), 0)
    L = chebop((lambda x, u: ml.ml_add(ml.diff(u), ml.ml_mtimes(2, ml.sum(ml.ml_mtimes(ml.ml_mtimes(ml.ml_sub(5, x), ml.sin(x)), u))))), d)
    x = chebfun('x', ml.ml_getfield(L, 'domain'))
    L = ml.ml_setfield(L, 'rbc', 1)
    rhs = ml.sin(ml.ml_mtimes(ml.pi, x))
    u = ml.ml_mldivide(L, rhs)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(L, u), rhs), ml.inf), 1e-10)) and ml.ml_bool(ml.ml_lt(ml.ml_sub(ml.ml_get(u, ml.ml_end(u, 0, 1)), 1), 1e-10))), 2)
    return pass_
