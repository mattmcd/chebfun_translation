"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_constructor2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_constructor2(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f1 = ml.ml_anon((lambda x, y: ml.ml_times(x, y)), '@(x,y)x.*y')
    f2 = ml.ml_anon((lambda x, y: ml.ml_mtimes(x, y)), '@(x,y)x*y')
    H1 = chebfun2v(f1, f1)
    H2 = chebfun2v(f2, f2, 'vectorize')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H2)), tol), 1)
    f1 = ml.ml_anon((lambda x, y: ml.ml_times(x, y)), '@(x,y)x.*y')
    f2 = ml.ml_anon((lambda x, y: ml.ml_mtimes(x, y)), '@(x,y)x*y')
    H1 = chebfun2v(f1, f1, ml.ml_horzcat(ml.ml_neg(2), 3, ml.ml_neg(1), 0))
    H2 = chebfun2v(f2, f2, 'vectorize', ml.ml_horzcat(ml.ml_neg(2), 3, ml.ml_neg(1), 0))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H2)), tol), 2)
    f1 = ml.ml_anon((lambda x, y: ml.ml_times(x, y)), '@(x,y)x.*y')
    f2 = ml.ml_anon((lambda x, y: ml.ml_mtimes(x, y)), '@(x,y)x*y')
    H1 = chebfun2v(f1, f1, f1)
    H2 = chebfun2v(f2, f2, f2, 'vectorize')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H2)), tol), 3)
    f1 = ml.ml_anon((lambda x, y: ml.ml_times(x, y)), '@(x,y)x.*y')
    f2 = ml.ml_anon((lambda x, y: ml.ml_mtimes(x, y)), '@(x,y)x*y')
    H1 = chebfun2v(f1, f1, f1, ml.ml_horzcat(ml.ml_neg(2), 3, ml.ml_neg(1), 0))
    H2 = chebfun2v(f2, f2, f2, 'vectorize', ml.ml_horzcat(ml.ml_neg(2), 3, ml.ml_neg(1), 0))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H2)), tol), 4)
    u = chebfun2(ml.ml_anon((lambda u, v: u), '@(u,v)u'), ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi), ml.ml_neg(1), 1))
    v = chebfun2(ml.ml_anon((lambda u, v: v), '@(u,v)v'), ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi), ml.ml_neg(1), 1))
    x = ml.ml_times(ml.ml_add(1, ml.ml_times(ml.ml_mtimes(0.5, v), ml.cos(ml.ml_mrdivide(u, 2)))), ml.cos(u))
    y = ml.ml_times(ml.ml_add(1, ml.ml_times(ml.ml_mtimes(0.5, v), ml.cos(ml.ml_mrdivide(u, 2)))), ml.sin(u))
    z = ml.ml_times(ml.ml_mtimes(0.5, v), ml.sin(ml.ml_mrdivide(u, 2)))
    r = ml.ml_vertcat(x, y, z)
    ru = ml.diff(r, 1, 1)
    rv = ml.diff(r, 1, 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_mtimes(ml.ml_ctranspose(ru), rv), ml.inf), ml.ml_mtimes(10, tol)), 5)
    V = ml.ml_vertcat(ml.sin(ml.ml_mtimes(5, u)), ml.cos(ml.ml_mtimes(5, v)), 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_getfield(V, 'nComponents'), 3), 6)
    return pass_
