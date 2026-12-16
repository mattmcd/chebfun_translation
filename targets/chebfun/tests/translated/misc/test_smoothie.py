"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_smoothie.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
smoothie = LazySymbol('chebfun_target.translated.smoothie', 'smoothie')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_smoothie(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    f = smoothie()
    s = ml.std(f)
    pass_ = ml.ml_set(pass_, ml.ml_and(ml.ml_gt(s, 0.2), ml.ml_lt(s, 5)), 1)
    f = smoothie('trig')
    s = ml.std(f)
    pass_ = ml.ml_set(pass_, ml.ml_and(ml.ml_gt(s, 0.2), ml.ml_lt(s, 5)), 2)
    f = smoothie(ml.ml_horzcat(ml.ml_neg(0.1), 0.1))
    s = ml.std(f)
    pass_ = ml.ml_set(pass_, ml.ml_and(ml.ml_gt(s, 0.1), ml.ml_lt(s, 5)), 3)
    f = smoothie(ml.ml_horzcat(ml.ml_neg(3), 3))
    s = ml.std(f)
    pass_ = ml.ml_set(pass_, ml.ml_and(ml.ml_gt(s, 0.2), ml.ml_lt(s, 5)), 4)
    f = smoothie('complex')
    s = ml.std(f)
    pass_ = ml.ml_set(pass_, ml.ml_and(ml.ml_gt(s, 0.2), ml.ml_lt(s, 5)), 5)
    f = smoothie('trig', 'complex', ml.ml_horzcat(ml.ml_neg(7), ml.ml_neg(6)))
    s = ml.std(f)
    pass_ = ml.ml_set(pass_, ml.ml_and(ml.ml_gt(s, 0.2), ml.ml_lt(s, 5)), 6)
    f = smoothie(3)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.size(f, 2), 3), 7)
    return pass_
