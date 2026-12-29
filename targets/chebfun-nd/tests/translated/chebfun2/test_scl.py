"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_scl.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_scl(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(10, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_mtimes(ml.eps, ml.cos(ml.ml_times(x, y)))), '@(x,y)eps*cos(x.*y)'))
    err = ml.norm(ml.ml_sub(ml.ml_mtimes(ml.eps, f), g))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(err, tol), j)
    j = ml.ml_add(j, 1)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_mrdivide(ml.ml_times(ml.ml_mrdivide(x, ml.eps), y), ml.eps))), '@(x,y)cos(x/eps.*y/eps)'), ml.ml_mtimes(ml.eps, ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1)))
    err = ml.abs(ml.ml_sub(ml.ml_get(f, 1, 1), ml.ml_get(g, ml.eps, ml.eps)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(err, tol), j)
    j = ml.ml_add(j, 1)
    err = ml.abs(ml.ml_sub(ml.ml_get(f, ml.ml_mrdivide(ml.pi, 6), 1), ml.ml_get(g, ml.ml_mrdivide(ml.ml_mtimes(ml.eps, ml.pi), 6), ml.eps)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(err, tol), j)
    j = ml.ml_add(j, 1)
    return pass_
