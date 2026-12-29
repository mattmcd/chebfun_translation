"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_twocomponents.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_twocomponents(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e5, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'))
    F1 = chebfun2v(f, f)
    F2 = chebfun2v(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_anon((lambda x, y: x), '@(x,y)x'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F1, F2)), tol), j)
    j = ml.ml_add(j, 1)
    d = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1)
    f = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'), d)
    F1 = chebfun2v(f, f, d)
    F2 = chebfun2v(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_anon((lambda x, y: x), '@(x,y)x'), d)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F1, F2)), tol), j)
    j = ml.ml_add(j, 1)
    G = chebfun2v(f, ml.ml_mtimes(2, f))
    H = ml.ml_add(F1, G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(H, 1, 1), ml.ml_ctranspose(ml.ml_horzcat(2, 3)))), tol), j)
    j = ml.ml_add(j, 1)
    H = ml.ml_add(G, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 1), ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 6), ml.ml_ctranspose(ml.ml_horzcat(1, 2)))), 1)), tol), j)
    j = ml.ml_add(j, 1)
    H = ml.ml_add(G, ml.ml_horzcat(1, 2))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 1), ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 6), ml.ml_ctranspose(ml.ml_horzcat(1, 2)))), ml.ml_ctranspose(ml.ml_horzcat(1, 2)))), tol), j)
    j = ml.ml_add(j, 1)
    H = ml.ml_add(1, G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 1), ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 6), ml.ml_ctranspose(ml.ml_horzcat(1, 2)))), 1)), tol), j)
    j = ml.ml_add(j, 1)
    H = ml.ml_add(ml.ml_horzcat(1, 2), G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 1), ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 6), ml.ml_ctranspose(ml.ml_horzcat(1, 2)))), ml.ml_ctranspose(ml.ml_horzcat(1, 2)))), tol), j)
    j = ml.ml_add(j, 1)
    G = chebfun2v(f, ml.ml_mtimes(2, f))
    H = ml.ml_times(G, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 1), ml.ml_get(G, ml.ml_mrdivide(ml.pi, 6), 1))), tol), j)
    j = ml.ml_add(j, 1)
    H = ml.ml_times(G, ml.ml_ctranspose(ml.ml_horzcat(1, 2)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 1), ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 6), ml.ml_ctranspose(ml.ml_horzcat(1, 4))))), tol), j)
    j = ml.ml_add(j, 1)
    H = ml.ml_times(1, G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 1), ml.ml_get(G, ml.ml_mrdivide(ml.pi, 6), 1))), tol), j)
    j = ml.ml_add(j, 1)
    H = ml.ml_times(ml.ml_ctranspose(ml.ml_horzcat(1, 2)), G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 1), ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 6), ml.ml_ctranspose(ml.ml_horzcat(1, 4))))), tol), j)
    j = ml.ml_add(j, 1)
    G = chebfun2v(f, ml.ml_mtimes(2, f))
    H = ml.ml_mtimes(G, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 1), ml.ml_get(G, ml.ml_mrdivide(ml.pi, 6), 1))), tol), j)
    j = ml.ml_add(j, 1)
    H = ml.ml_mtimes(ml.ml_ctranspose(G), ml.ml_ctranspose(ml.ml_horzcat(1, 2)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H, ml.ml_add(f, ml.ml_mtimes(4, f)))), tol), j)
    j = ml.ml_add(j, 1)
    H = ml.ml_mtimes(1, G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(H, ml.ml_mrdivide(ml.pi, 6), 1), ml.ml_get(G, ml.ml_mrdivide(ml.pi, 6), 1))), tol), j)
    j = ml.ml_add(j, 1)
    try:
        H = ml.ml_mtimes(ml.ml_ctranspose(ml.ml_horzcat(1, 2)), G)
    except Exception:
        pass_ = ml.ml_set_cow(pass_, 1, j)
        j = ml.ml_add(j, 1)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(x, y))), '@(x,y)sin(x.*y)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('curl', ml.ml_add(F1, G)), ml.ml_add(ml.ml_dispatch('curl', F1), ml.ml_dispatch('curl', G)))), ml.ml_mtimes(100, tol)), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('divergence', ml.ml_mtimes(f, G)), ml.ml_add(ml.dot(G, ml.ml_dispatch('grad', f)), ml.ml_times(f, ml.ml_dispatch('divergence', G))))), ml.ml_mtimes(100, tol)), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_add(ml.diff(ml.ml_dispatch('curl', G), 1, 1), ml.diff(ml.ml_dispatch('curl', G), 1, 2))), ml.ml_mtimes(10, tol)), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('divergence', ml.ml_dispatch('grad', f)), ml.ml_dispatch('laplacian', f))), ml.ml_mtimes(10, tol)), j)
    j = ml.ml_add(j, 1)
    return pass_
