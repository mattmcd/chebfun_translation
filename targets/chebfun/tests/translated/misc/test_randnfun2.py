"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_randnfun2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_randnfun2(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    ml.rng(0)
    f = randnfun2(0.1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('mean2', ml.ml_power(f, 2)), 1)), 0.1), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_dispatch('mean2', f)), 0.1), 2)
    ml.rng(0)
    g = randnfun2(0.1, ml.ml_horzcat(2, 4, ml.ml_neg(1), 1))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, 0.5, 0.5), ml.ml_get(g, 3.5, 0.5))), 1e-12), 3)
    ml.rng(0)
    h = randnfun2(0.2, ml.ml_horzcat(ml.ml_neg(2), 2, 0, 4))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, 0.5, 0.5), ml.ml_get(h, 1, 3))), 1e-12), 4)
    f = randnfun2(1e6)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.diff(f), 'fro'), 1e-4), 5)
    ml.rng(0)
    f = randnfun2(0.1, 'trig')
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('mean2', ml.ml_power(f, 2)), 1)), 0.1), 6)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_dispatch('mean2', f)), 0.1), 7)
    ml.rng(0)
    g = randnfun2(0.1, 'trig', ml.ml_horzcat(2, 4, ml.ml_neg(1), 1))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, 0.5, 0.5), ml.ml_get(g, 3.5, 0.5))), 1e-12), 8)
    ml.rng(0)
    h = randnfun2('trig', 0.2, ml.ml_horzcat(ml.ml_neg(2), 2, 0, 4))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, 0.5, 0.5), ml.ml_get(h, 1, 3))), 1e-12), 9)
    f = randnfun2(6, 'trig')
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.diff(f), 'fro'), 0), 10)
    ml.rng(0)
    f1 = ml.ml_mtimes(ml.sqrt(10), randnfun2(0.1))
    ml.rng(0)
    f2 = randnfun2(0.1, 'big')
    ml.rng(0)
    f3 = randnfun2(0.1, 'norm')
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(f1, f2)), 0), 11)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(f2, f3)), 0), 12)
    return pass_
