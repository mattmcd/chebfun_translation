"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_uminus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_uminus(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e5, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    dom = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1), ml.ml_horzcat(ml.ml_neg(2), 2, ml.ml_neg(2), 2, ml.ml_neg(2), 2), ml.ml_horzcat(ml.ml_neg(1), ml.pi, 0, ml.ml_mtimes(2, ml.pi), ml.ml_neg(ml.pi), ml.pi))
    for j in ml.ml_iter(ml.ml_colon(1, ml.size(dom, 1))):
        f = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'), ml.ml_get(dom, j, ml.ML_COLON))
        uminusF = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_neg(ml.cos(ml.ml_times(ml.ml_times(x, y), z)))), '@(x,y,z)-cos(x.*y.*z)'), ml.ml_get(dom, j, ml.ML_COLON))
        tolk = ml.ml_mtimes(ml.norm(ml.ml_get(dom, j, ml.ML_COLON), ml.inf), tol)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_neg(f), uminusF)), tolk), j)
    return pass_
