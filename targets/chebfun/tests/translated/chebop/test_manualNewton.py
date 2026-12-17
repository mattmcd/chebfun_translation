"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_manualNewton.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_manualNewton(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    L = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc2)
    L = chebop((lambda x, u: ml.ml_sub(ml.ml_mtimes(0.001, ml.diff(u, 2)), ml.ml_power(u, 3))))
    L = ml.ml_setfield(L, 'lbc', 1)
    L = ml.ml_setfield(L, 'rbc', ml.ml_neg(1))
    u = chebfun('-x')
    nrmdu = ml.Inf
    while ml.ml_bool(ml.ml_gt(nrmdu, 1e-10)):
        r = ml.ml_mtimes(L, u)
        J = ml.ml_dispatch('linearize', L, u)
        du = ml.ml_neg(ml.ml_mldivide(J, r, pref))
        u = ml.ml_add(u, du)
        nrmdu = ml.norm(du)
    pass_ = 1
    return pass_
