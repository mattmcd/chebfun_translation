"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_randnfundisk.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_randnfundisk(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    ml.rng(0)
    f = randnfundisk(0.2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('mean2', ml.ml_power(f, 2)), 1)), 0.1), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_dispatch('mean2', f)), 0.1), 2)
    f = randnfundisk(40)
    d = ml.ml_sub(ml.ml_dispatch('max2', f), ml.ml_dispatch('min2', f))
    pass_ = ml.ml_set(pass_, ml.ml_and(ml.ml_lt(d, 0.5), ml.ml_gt(d, 0.001)), 3)
    return pass_
