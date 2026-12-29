"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3v/test_twocomponents.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_twocomponents(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e5, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
    F1 = chebfun3v(f, f)
    F2 = chebfun3v(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F1, F2)), tol), 1)
    dom = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1)
    f = chebfun3(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), dom)
    F1 = chebfun3v(f, f, dom)
    F2 = chebfun3v(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), dom)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F1, F2)), tol), 2)
    G = chebfun3v(f, ml.ml_mtimes(2, f))
    H = ml.ml_add(F1, G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(H, 1, 1, 1), ml.ml_ctranspose(ml.ml_horzcat(2, 3)))), tol), 3)
    H = ml.ml_add(G, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 1, 1), ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 6), ml.ml_ctranspose(ml.ml_horzcat(1, 2)))), 1)), tol), 4)
    H = ml.ml_add(G, ml.ml_horzcat(1, 2))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 1, 1), ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 6), ml.ml_ctranspose(ml.ml_horzcat(1, 2)))), ml.ml_ctranspose(ml.ml_horzcat(1, 2)))), tol), 5)
    H = ml.ml_add(1, G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 1, 1), ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 6), ml.ml_ctranspose(ml.ml_horzcat(1, 2)))), 1)), tol), 6)
    H = ml.ml_add(ml.ml_horzcat(1, 2), G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 1, 1), ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 6), ml.ml_ctranspose(ml.ml_horzcat(1, 2)))), ml.ml_ctranspose(ml.ml_horzcat(1, 2)))), tol), 7)
    G = chebfun3v(f, ml.ml_mtimes(2, f))
    H = ml.ml_times(G, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 1, 1), ml.ml_get(G, ml.ml_mrdivide(ml.pi, 6), 1, 1))), tol), 8)
    H = ml.ml_times(G, ml.ml_ctranspose(ml.ml_horzcat(1, 2)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 1, 1), ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 6), ml.ml_ctranspose(ml.ml_horzcat(1, 4))))), tol), 9)
    H = ml.ml_times(1, G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 1, 1), ml.ml_get(G, ml.ml_mrdivide(ml.pi, 6), 1, 1))), tol), 10)
    H = ml.ml_times(ml.ml_ctranspose(ml.ml_horzcat(1, 2)), G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 1, 1), ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 6), ml.ml_ctranspose(ml.ml_horzcat(1, 4))))), tol), 11)
    G = chebfun3v(f, ml.ml_mtimes(2, f))
    H = ml.ml_mtimes(G, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 1, 1), ml.ml_get(G, ml.ml_mrdivide(ml.pi, 6), 1, 1))), tol), 12)
    H = ml.ml_mtimes(ml.ml_ctranspose(G), ml.ml_ctranspose(ml.ml_horzcat(1, 2)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H, ml.ml_add(f, ml.ml_mtimes(4, f)))), tol), 13)
    H = ml.ml_mtimes(1, G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 1, 1), ml.ml_get(G, ml.ml_mrdivide(ml.pi, 6), 1, 1))), tol), 14)
    try:
        H = ml.ml_mtimes(ml.ml_ctranspose(ml.ml_horzcat(1, 2)), G)
    except Exception:
        pass_ = ml.ml_set_cow(pass_, 1, 15)
    return pass_
