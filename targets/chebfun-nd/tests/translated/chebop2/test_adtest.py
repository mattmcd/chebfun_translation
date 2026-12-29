"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_adtest.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_adtest(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps')
    N = chebop2(ml.ml_anon((lambda u: ml.ml_add(ml.ml_dispatch('diffx', u, 2), ml.ml_dispatch('diffy', u, 2))), '@(u)diffx(u,2)+diffy(u,2)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(N, 'coeffs'), ml.ml_vertcat(ml.ml_horzcat(0, 0, 1), ml.ml_horzcat(0, 0, 0), ml.ml_horzcat(1, 0, 0)))), tol), 1)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_add(ml.ml_add(ml.ml_dispatch('diffx', u, 2), ml.ml_dispatch('diffy', u, 2)), ml.ml_mtimes(ml.pi, u))), '@(u)diffx(u,2)+diffy(u,2)+pi*u'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(N, 'coeffs'), ml.ml_vertcat(ml.ml_horzcat(ml.pi, 0, 1), ml.ml_horzcat(0, 0, 0), ml.ml_horzcat(1, 0, 0)))), tol), 2)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_dispatch('diffx', u, 3), ml.ml_dispatch('diffx', ml.ml_dispatch('diffy', u, 1), 2)), ml.ml_dispatch('diffy', u, 2)), ml.ml_mtimes(ml.pi, u))), '@(u)diffx(u,3)+diffx(diffy(u,1),2)+diffy(u,2)+pi*u'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(N, 'coeffs'), ml.ml_vertcat(ml.ml_horzcat(ml.pi, 0, 1), ml.ml_horzcat(0, 0, 0), ml.ml_horzcat(0, 1, 0), ml.ml_horzcat(1, 0, 0)))), tol), 3)
    x = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'))
    y = chebfun2(ml.ml_anon((lambda x, y: y), '@(x,y)y'))
    N = chebop2(ml.ml_anon((lambda x, y, u: ml.ml_add(ml.ml_add(ml.diff(u, 1, 2), ml.diff(u, 2, 1)), ml.ml_times(x, u))), '@(x,y,u)diff(u,1,2)+diff(u,2,1)+x.*u'))
    CC = ml.ml_getfield(N, 'coeffs')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_cell_get(CC, 1, 1), x)), ml.ml_mtimes(10, tol)), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(ml.ml_cell_get(CC, 1, 2), ml.ml_mtimes(0, x)), 1)), ml.ml_mtimes(20, tol)), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(ml.ml_cell_get(CC, 3, 1), ml.ml_mtimes(0, x)), 1)), ml.ml_mtimes(20, tol)), 6)
    x = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'))
    y = chebfun2(ml.ml_anon((lambda x, y: y), '@(x,y)y'))
    N = chebop2(ml.ml_anon((lambda x, y, u: ml.ml_add(ml.diff(u, 1, 2), ml.ml_times(x, ml.diff(u, 2, 1)))), '@(x,y,u)diff(u,1,2)+x.*diff(u,2,1)'))
    CC = ml.ml_getfield(N, 'coeffs')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_cell_get(CC, 3, 1), x)), ml.ml_mtimes(10, tol)), 7)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(ml.ml_cell_get(CC, 1, 2), ml.ml_mtimes(0, x)), 1)), ml.ml_mtimes(20, tol)), 8)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_cell_get(CC, 1, 1), ml.ml_mtimes(0, x))), ml.ml_mtimes(20, tol)), 9)
    return pass_
