"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_mean.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_mean(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps')
    j = 1
    f = chebfun2(ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(ml.ml_sub(x, 0.1), y))), '@(x,y)sin((x-.1).*y)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('mean2', f), ml.ml_mrdivide(ml.ml_dispatch('sum2', f), 4))), tol), j)
    j = ml.ml_add(j, 1)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(ml.ml_sub(x, 0.1), y))), '@(x,y)sin((x-.1).*y)'), ml.ml_horzcat(ml.ml_neg(2), 3, ml.ml_neg(1), 4))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('mean2', f), ml.ml_mrdivide(ml.ml_dispatch('sum2', f), 25))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.mean(f, 1), ml.ml_mrdivide(ml.sum(f, 1), 5))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.mean(f, 2), ml.ml_mrdivide(ml.sum(f, 2), 5))), tol), j)
    j = ml.ml_add(j, 1)
    return pass_
