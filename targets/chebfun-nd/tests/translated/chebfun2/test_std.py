"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_std.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_std(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f1 = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_power(y, 2), x)), '@(x,y)y.^2+x'))
    f2 = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_power(x, 2), y)), '@(x,y)x.^2+y'))
    exact = chebfun(ml.ml_anon((lambda x: ml.sqrt(ml.ml_mrdivide(4, 45))), '@(x)sqrt(4/45)'))
    s1 = ml.std(f1)
    ss1 = ml.std(f1, ml.ml_empty(), 1)
    s2 = ml.std(f2, ml.ml_empty(), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(s1, exact)), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ss1, exact)), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(s2, exact)), tol), 3)
    return pass_
