"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_besselroots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
besselroots = LazySymbol('chebfun_target.translated.besselroots', 'besselroots')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_besselroots(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    res = (lambda v: ml.norm(ml.besselj(v, besselroots(v, 30)), ml.Inf))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_get(res, 0), 1e-12), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_get(res, ml.ml_neg(1)), 1e-10), 2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_get(res, 2.5), 1e-10), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_get(res, 4), 1e-10), 4)
    res = ml.besselj(6, besselroots(6, 30))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(res, ml.ml_colon(1, 6)), ml.Inf), 1e-2)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(res, ml.ml_colon(7, ml.ml_end(res, 0, 1))), ml.Inf), 1e-8))), 5)
    res = ml.besselj(7, besselroots(7, 30))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(res, ml.ml_colon(1, 6)), ml.Inf), 1e-2)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(res, ml.ml_colon(7, ml.ml_end(res, 0, 1))), ml.Inf), 1e-8))), 6)
    return pass_
