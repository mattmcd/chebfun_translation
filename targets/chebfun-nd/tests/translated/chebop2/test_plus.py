"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_plus(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps')
    N1 = chebop2(ml.ml_anon((lambda u: ml.diff(u, 2, 2)), '@(u)diff(u,2,2)'))
    N2 = chebop2(ml.ml_anon((lambda x, y, u: ml.diff(u, 2, 1)), '@(x,y,u)diff(u,2,1)'))
    N = ml.ml_add(N1, N2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_getfield(N, 'xorder'), 2), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_getfield(N, 'yorder'), 2), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cell2mat(ml.ml_getfield(N, 'coeffs')), ml.ml_vertcat(ml.ml_horzcat(0, 0, 1), ml.ml_horzcat(0, 0, 0), ml.ml_horzcat(1, 0, 0)))), tol), 3)
    return pass_
