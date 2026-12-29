"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_constructor.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_constructor(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    D = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1), ml.ml_horzcat(ml.ml_neg(2), 3, 0, 1))
    for kk in ml.ml_iter(ml.ml_colon(1, ml.size(D, 1))):
        d = ml.ml_get(D, kk, ml.ML_COLON)
        f1 = ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)')
        f2 = ml.ml_anon((lambda x, y: ml.ml_add(ml.sin(x), ml.cos(y))), '@(x,y)sin(x)+cos(y)')
        f3 = ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_sub(ml.exp(x), ml.exp(ml.ml_neg(y))), x)), '@(x,y)exp(x)-exp(-y)+x')
        g1 = chebfun2(f1, d)
        g2 = chebfun2(f2, d)
        g3 = chebfun2(f3, d)
        H1 = chebfun2v(f1, f2, d)
        H2 = chebfun2v(f1, g2, d)
        H3 = chebfun2v(g1, f2, d)
        H4 = chebfun2v(g1, g2, d)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H2)), tol), 1)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H3)), tol), 2)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H4)), tol), 3)
        H1 = chebfun2v(f1, f2, f3, d)
        H2 = chebfun2v(f1, f2, g3, d)
        H3 = chebfun2v(f1, g2, f3, d)
        H4 = chebfun2v(g1, f2, f3, d)
        H5 = chebfun2v(g1, g2, f3, d)
        H6 = chebfun2v(g1, f2, g3, d)
        H7 = chebfun2v(f1, g2, g3, d)
        H8 = chebfun2v(g1, g2, g3, d)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H2)), tol), 4)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H3)), tol), 5)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H4)), tol), 6)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H5)), tol), 7)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H6)), tol), 8)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H7)), tol), 9)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H8)), tol), 10)
    return pass_
