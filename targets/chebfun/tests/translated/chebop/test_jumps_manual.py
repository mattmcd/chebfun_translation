"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_jumps_manual.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_jumps_manual(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tol = ml.ml_mtimes(1e1, ml.ml_getfield(pref, 'bvpTol'))
    N = chebop((lambda s, V: ml.diff(V, 2)), ml.ml_horzcat(ml.ml_neg(1), 1))
    N = ml.ml_setfield(N, 'lbc', (lambda V: ml.ml_add(V, 1)))
    N = ml.ml_setfield(N, 'rbc', (lambda V: ml.ml_sub(V, 1)))
    N = ml.ml_setfield(N, 'bc', (lambda s, V: ml.ml_vertcat(ml.ml_sub(ml.ml_dispatch('jump', V, 0), 1), ml.ml_dispatch('jump', ml.diff(V), 0))))
    y = ml.ml_mldivide(N, 0)
    err = ml.ml_set(err, ml.norm(ml.ml_get(N, y), ml.inf), 1)
    jump1 = ml.ml_sub(ml.feval(y, 0, 'right'), ml.feval(y, 0, 'left'))
    err = ml.ml_set(err, ml.abs(ml.ml_sub(jump1, 1)), 2)
    jump2 = ml.ml_sub(ml.feval(ml.diff(y), 0, 'right'), ml.feval(ml.diff(y), 0, 'left'))
    err = ml.ml_set(err, ml.abs(jump2), 3)
    err = ml.ml_set(err, ml.abs(ml.ml_add(ml.ml_get(y, ml.ml_neg(1)), 1)), 4)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_get(y, 1), 1)), 5)
    pass_ = ml.ml_lt(err, tol)
    return pass_
