"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3v/test_threecomponents.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_threecomponents(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e5, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
    F1 = chebfun3v(f, f, f)
    F2 = chebfun3v(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F1, F2)), tol), 1)
    dom = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1)
    f = chebfun3(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), dom)
    F1 = chebfun3v(f, f, f, dom)
    F2 = chebfun3v(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), dom)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F1, F2)), tol), 2)
    G = chebfun3v(f, ml.ml_mtimes(2, f), ml.ml_mtimes(3, f))
    H = ml.ml_add(F1, G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(H, 1, 1, 1), ml.ml_ctranspose(ml.ml_horzcat(2, 3, 4)))), tol), 3)
    H = ml.ml_add(G, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 0.5, ml.ml_mrdivide(ml.pi, 2)), ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 6), ml.ml_ctranspose(ml.ml_horzcat(1, 2, 3)))), 1)), tol), 4)
    H = ml.ml_add(G, ml.ml_horzcat(1, 2, 3))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 0.5, ml.ml_mrdivide(ml.pi, 2)), ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 6), ml.ml_ctranspose(ml.ml_horzcat(1, 2, 3)))), ml.ml_ctranspose(ml.ml_horzcat(1, 2, 3)))), tol), 5)
    H = ml.ml_add(1, G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 0.5, ml.ml_mrdivide(ml.pi, 2)), ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 6), ml.ml_ctranspose(ml.ml_horzcat(1, 2, 3)))), 1)), tol), 6)
    H = ml.ml_add(ml.ml_horzcat(1, 2, 3), G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 0.5, ml.ml_mrdivide(ml.pi, 2)), ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 6), ml.ml_ctranspose(ml.ml_horzcat(1, 2, 3)))), ml.ml_ctranspose(ml.ml_horzcat(1, 2, 3)))), tol), 7)
    G = chebfun3v(f, ml.ml_mtimes(2, f), ml.ml_mtimes(3, f))
    H = ml.ml_times(G, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 0.5, ml.ml_mrdivide(ml.pi, 2)), ml.ml_get(G, ml.ml_mrdivide(ml.pi, 6), 0.5, ml.ml_mrdivide(ml.pi, 2)))), tol), 8)
    H = ml.ml_times(G, ml.ml_ctranspose(ml.ml_horzcat(1, 2, 3)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 0.5, ml.ml_mrdivide(ml.pi, 2)), ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 6), ml.ml_ctranspose(ml.ml_horzcat(1, 4, 9))))), tol), 9)
    H = ml.ml_times(1, G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 0.5, ml.ml_mrdivide(ml.pi, 2)), ml.ml_get(G, ml.ml_mrdivide(ml.pi, 6), 0.5, ml.ml_mrdivide(ml.pi, 2)))), tol), 10)
    H = ml.ml_times(ml.ml_ctranspose(ml.ml_horzcat(1, 2, 3)), G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 0.5, ml.ml_mrdivide(ml.pi, 2)), ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 6), ml.ml_ctranspose(ml.ml_horzcat(1, 4, 9))))), tol), 11)
    G = chebfun3v(f, ml.ml_mtimes(2, f), ml.ml_mtimes(3, f))
    H = ml.ml_mtimes(G, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 0.5, ml.ml_mrdivide(ml.pi, 2)), ml.ml_get(G, ml.ml_mrdivide(ml.pi, 6), 0.5, ml.ml_mrdivide(ml.pi, 2)))), tol), 12)
    H = ml.ml_mtimes(ml.ml_ctranspose(G), ml.ml_ctranspose(ml.ml_horzcat(1, 2, 3)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H, ml.ml_add(ml.ml_add(f, ml.ml_mtimes(4, f)), ml.ml_mtimes(9, f)))), tol), 13)
    H = ml.ml_mtimes(1, G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 0.5, ml.ml_mrdivide(ml.pi, 2)), ml.ml_get(G, ml.ml_mrdivide(ml.pi, 6), 0.5, ml.ml_mrdivide(ml.pi, 2)))), tol), 14)
    try:
        H = ml.ml_mtimes(ml.ml_ctranspose(ml.ml_horzcat(1, 2, 3)), G)
    except Exception:
        pass_ = ml.ml_set_cow(pass_, 1, 15)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)sin(x.*y.*z)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('curl', ml.ml_add(F1, G)), ml.ml_add(ml.ml_dispatch('curl', F1), ml.ml_dispatch('curl', G)))), ml.ml_mtimes(100, tol)), 16)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('divergence', ml.ml_mtimes(f, G)), ml.ml_add(ml.dot(G, ml.ml_dispatch('grad', f)), ml.ml_times(f, ml.ml_dispatch('divergence', G))))), ml.ml_mtimes(100, tol)), 17)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_dispatch('divergence', ml.ml_dispatch('curl', G))), ml.ml_mtimes(10, tol)), 18)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('divergence', ml.ml_dispatch('grad', f)), ml.ml_dispatch('laplacian', f))), ml.ml_mtimes(10, tol)), 19)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('curl', ml.ml_dispatch('curl', G)), ml.ml_sub(ml.ml_dispatch('grad', ml.ml_dispatch('divergence', G)), ml.ml_dispatch('laplacian', G)))), ml.ml_mtimes(10, tol)), 20)
    return pass_
