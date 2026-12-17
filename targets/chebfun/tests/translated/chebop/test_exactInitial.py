"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_exactInitial.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc1 = LazySymbol('chebfun_target.translated.chebcolloc1._class', 'chebcolloc1')
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_exactInitial(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tol = 1e-7
    dom = ml.ml_horzcat(0, 10)
    N = chebop((lambda x, u: ml.ml_add(ml.diff(u, 2), ml.sin(u))), dom)
    rhs = 0
    N = ml.ml_setfield(N, 'bc', (lambda x, u: ml.ml_vertcat(ml.ml_sub(ml.ml_get(u, 0), 2), ml.ml_sub(ml.ml_get(u, 10), 2))))
    x = chebfun((lambda x: x), dom)
    N = ml.ml_setfield(N, 'init', ml.ml_times(2, ml.cos(ml.ml_rdivide(ml.ml_times(ml.ml_times(2, ml.pi), x), 10))))
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc2)
    u = ml.ml_dispatch('solvebvp', N, rhs, pref)
    err = ml.ml_set(err, ml.norm(ml.ml_get(N, u)), 1)
    N = ml.ml_setfield(N, 'init', u)
    u = ml.ml_dispatch('solvebvp', N, rhs, pref)
    err = ml.ml_set(err, ml.norm(ml.ml_get(N, u)), 2)
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc1)
    u = ml.ml_dispatch('solvebvp', N, rhs, pref)
    err = ml.ml_set(err, ml.norm(ml.ml_get(N, u)), 3)
    pref = ml.ml_setfield(pref, 'discretization', ultraS)
    u = ml.ml_dispatch('solvebvp', N, rhs, pref)
    err = ml.ml_set(err, ml.norm(ml.ml_get(N, u)), 4)
    pass_ = ml.ml_lt(err, tol)
    return pass_
