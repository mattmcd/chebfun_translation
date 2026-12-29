"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_vectoriseFlag.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_vectoriseFlag(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(10, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f1 = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'))
    f2 = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'), 'vectorize')
    f3 = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1), 'vectorize')
    f4 = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'), 'vectorize', ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f1, f2)), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f1, f3)), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f1, f4)), tol), 3)
    f1 = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(x, y)), '@(x,y)x.*y'))
    f2 = chebfun2(ml.ml_anon((lambda x, y: ml.ml_mtimes(x, y)), '@(x,y)x*y'), 'vectorize')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f1, f2)), tol), 4)
    g = chebfun2(ml.ml_anon((lambda z: ml.sum(ml.ml_power(z, ml.ml_colon(0, 9)))), '@(z)sum(z.^(0:9))'), ml.ml_mrdivide(ml.ml_mtimes(ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1), ml.pi), 2), 'vectorise')
    r = ml.roots(g)
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_lt(ml.abs(ml.ml_sub(ml.abs(r), 1)), ml.ml_mtimes(50, tol))), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.sum(r), 1)), ml.ml_mtimes(100, tol)), 6)
    return pass_
