"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3v/test_constructor.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_constructor(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    doms = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1), ml.ml_horzcat(ml.ml_neg(2), 3, 0, 1, 2, 4))
    for j in ml.ml_iter(ml.ml_colon(1, ml.size(doms, 1))):
        dom = ml.ml_get(doms, j, ml.ML_COLON)
        f1 = ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)')
        f2 = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.sin(ml.ml_add(x, z)), ml.cos(y))), '@(x,y,z)sin(x+z)+cos(y)')
        f3 = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_sub(ml.exp(x), ml.exp(ml.ml_neg(y))), z)), '@(x,y,z)exp(x)-exp(-y)+z')
        g1 = chebfun3(f1, dom)
        g2 = chebfun3(f2, dom)
        g3 = chebfun3(f3, dom)
        H1 = chebfun3v(f1, f2, dom)
        H2 = chebfun3v(f1, g2, dom)
        H3 = chebfun3v(g1, f2, dom)
        H4 = chebfun3v(g1, g2, dom)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H2)), tol), j, 1)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H3)), tol), j, 2)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H4)), tol), j, 3)
        H1 = chebfun3v(f1, f2, f3, dom)
        H2 = chebfun3v(f1, f2, g3, dom)
        H3 = chebfun3v(f1, g2, f3, dom)
        H4 = chebfun3v(g1, f2, f3, dom)
        H5 = chebfun3v(g1, g2, f3, dom)
        H6 = chebfun3v(g1, f2, g3, dom)
        H7 = chebfun3v(f1, g2, g3, dom)
        H8 = chebfun3v(g1, g2, g3, dom)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H2)), tol), j, 4)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H3)), tol), j, 5)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H4)), tol), j, 6)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H5)), tol), j, 7)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H6)), tol), j, 8)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H7)), tol), j, 9)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H8)), tol), j, 10)
    return pass_
