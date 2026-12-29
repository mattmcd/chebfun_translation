"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_minus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_minus(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e5, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    D = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1), ml.ml_horzcat(ml.ml_neg(2), 2, ml.ml_neg(2), 2), ml.ml_horzcat(ml.ml_neg(1), ml.pi, 0, ml.ml_mtimes(2, ml.pi)))
    for r in ml.ml_iter(ml.ml_colon(1, ml.size(D, 1))):
        f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'), ml.ml_get(D, r, ml.ML_COLON))
        g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_add(x, y), ml.ml_times(x, y))), '@(x,y)x+y+x.*y'), ml.ml_get(D, r, ml.ML_COLON))
        FminusG = chebfun2(ml.ml_anon((lambda x, y: ml.ml_sub(ml.cos(ml.ml_times(x, y)), ml.ml_add(ml.ml_add(x, y), ml.ml_times(x, y)))), '@(x,y)cos(x.*y)-(x+y+x.*y)'), ml.ml_get(D, r, ml.ML_COLON))
        tolr = ml.ml_mtimes(ml.norm(ml.ml_get(D, r, ml.ML_COLON), ml.inf), tol)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(f, g), FminusG)), ml.ml_mtimes(10, tolr)), j)
        j = ml.ml_add(j, 1)
    return pass_
