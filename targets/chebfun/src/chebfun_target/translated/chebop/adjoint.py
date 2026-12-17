"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/adjoint.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def adjoint(N: Any = _UNSET, u: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (N, u) if _a is not _UNSET])
    Nstar = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        u = ml.ml_mtimes(0, ml.ml_getfield(N, 'init'))
    L = ml.ml_dispatch('linearize', N, u)
    n = ml.max(ml.max(ml.ml_getfield(L, 'diffOrder')))
    if ml.ml_bool(ml.ml_eq(n, 0)):
        Nstar = N
        return Nstar
    _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, ml.ml_dispatch, 'linopAdjoint', L, ml.ml_dispatch('getBCType', N))
    Lstar = _out_0
    op = _out_1
    bcOpL = _out_2
    bcOpR = _out_3
    bcOpM = _out_4
    Nstar = chebop(ml.ml_getfield(Lstar, 'domain'))
    Nstar = ml.ml_setfield(Nstar, 'op', op)
    Nstar = ml.ml_setfield(Nstar, 'lbc', bcOpL)
    Nstar = ml.ml_setfield(Nstar, 'rbc', bcOpR)
    Nstar = ml.ml_setfield(Nstar, 'bc', bcOpM)
    return Nstar
