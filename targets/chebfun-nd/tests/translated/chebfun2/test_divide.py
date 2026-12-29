"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_divide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_divide(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_rdivide(ml.cos(ml.ml_times(x, y)), 2)), '@(x,y)cos(x.*y)./2'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_rdivide(f, 2), g)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mrdivide(f, 2), g)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_ldivide(2, f), g)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mldivide(2, f), g)), tol), j)
    j = ml.ml_add(j, 1)
    return pass_
