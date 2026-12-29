"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_transpose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_transpose(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.ml_ctranspose(f))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.ml_transpose(f))), tol), j)
    j = ml.ml_add(j, 1)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(ml.ml_times(x, y)), x)), '@(x,y)cos(x.*y)+x'), ml.ml_horzcat(ml.ml_neg(3), 4, ml.ml_neg(1), 0))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(ml.ml_times(x, y)), y)), '@(x,y)cos(x.*y)+y'), ml.ml_horzcat(ml.ml_neg(1), 0, ml.ml_neg(3), 4))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_ctranspose(f), g)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_transpose(f), g)), tol), j)
    j = ml.ml_add(j, 1)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(ml.ml_times(x, y)), ml.ml_mtimes(1j, x))), '@(x,y)cos(x.*y)+1i*x'), ml.ml_horzcat(ml.ml_neg(3), 4, ml.ml_neg(1), 0))
    g1 = chebfun2(ml.ml_anon((lambda x, y: ml.ml_sub(ml.cos(ml.ml_times(x, y)), ml.ml_mtimes(1j, y))), '@(x,y)cos(x.*y)-1i*y'), ml.ml_horzcat(ml.ml_neg(1), 0, ml.ml_neg(3), 4))
    g2 = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(ml.ml_times(x, y)), ml.ml_mtimes(1j, y))), '@(x,y)cos(x.*y)+1i*y'), ml.ml_horzcat(ml.ml_neg(1), 0, ml.ml_neg(3), 4))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_ctranspose(f), g1)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_transpose(f), g2)), tol), j)
    j = ml.ml_add(j, 1)
    f = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_horzcat(0, 1, 2, 3))
    g = ml.ml_ctranspose(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_getfield(f, 'domain'), ml.ml_get(ml.ml_getfield(g, 'domain', False), ml.ml_horzcat(ml.ml_colon(3, 4), ml.ml_colon(1, 2))))), 0), j)
    j = ml.ml_add(j, 1)
    return pass_
