"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_system3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_system3(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    N = chebop((lambda x, u, v: ml.ml_vertcat(ml.ml_add(ml.diff(u, 2), ml.sin(v)), ml.ml_add(ml.cos(u), ml.diff(v, 2)))))
    N = ml.ml_setfield(N, 'lbc', (lambda u, v: ml.ml_vertcat(ml.ml_sub(u, 2), ml.ml_sub(v, 1))))
    N = ml.ml_setfield(N, 'rbc', (lambda u, v: ml.ml_vertcat(ml.ml_sub(u, 2), ml.ml_add(v, 1))))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'solvebvp', N, ml.ml_vertcat(0, 0), pref)
    u = _out_0
    v = _out_1
    info1 = _out_2
    pass_ = ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(v, 0.2), ml.ml_neg(0.371250985730553))), 1e-8)
    return pass_
