"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_undampedNewton.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_undampedNewton(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    pref = ml.ml_setfield(pref, 'damping', 0)
    dom = ml.ml_horzcat(0, 10)
    x = chebfun((lambda x: x), dom)
    f = ml.sin(x)
    N = chebop((lambda u: ml.ml_sub(ml.ml_add(ml.diff(u, 2), u), ml.ml_power(u, 3))), dom, 1, ml.ml_neg(1))
    u = ml.ml_dispatch('solvebvp', N, f, pref)
    err = ml.norm(ml.ml_sub(ml.ml_get(N, u), f))
    pass_ = ml.ml_lt(err, 1e-8)
    return pass_
