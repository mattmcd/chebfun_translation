"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefunv/test_minandmax2est.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
isSubset = LazySymbol('chebfun_target.translated.isSubset', 'isSubset')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_minandmax2est(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    F = spherefunv(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'), ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'))
    rangeF = ml.ml_dispatch('minandmax2est', F)
    pass_ = ml.ml_set_cow(pass_, isSubset(rangeF, ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1), tol), 1)
    return pass_
