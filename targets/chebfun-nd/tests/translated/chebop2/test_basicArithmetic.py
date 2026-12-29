"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_basicArithmetic.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_basicArithmetic(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(10, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    N1 = chebop2(ml.ml_anon((lambda x, y, u: ml.diff(u, 2, 2)), '@(x,y,u)diff(u,2,2)'))
    N2 = chebop2(ml.ml_anon((lambda x, y, u: ml.ml_times(x, ml.diff(u, 2, 1))), '@(x,y,u)x.*diff(u,2,1)'))
    N = ml.ml_add(N1, N2)
    EXACT = chebop2(ml.ml_anon((lambda x, y, u: ml.ml_add(ml.diff(u, 2, 2), ml.ml_times(x, ml.diff(u, 2, 1)))), '@(x,y,u)diff(u,2,2)+x.*diff(u,2,1)'))
    ERROR = ml.ml_sub(N, EXACT)
    err = 0
    C = ml.ml_getfield(ERROR, 'coeffs')
    for jj in ml.ml_iter(ml.ml_colon(1, ml.size(C, 1))):
        for kk in ml.ml_iter(ml.ml_colon(1, ml.size(C, 2))):
            err = ml.ml_add(err, ml.norm(ml.ml_cell_get(C, jj, kk)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(err), tol), 1)
    N1 = chebop2(ml.ml_anon((lambda u: ml.diff(u, 2, 2)), '@(u)diff(u,2,2)'))
    N2 = chebop2(ml.ml_anon((lambda x, y, u: ml.ml_times(x, ml.diff(u, 2, 1))), '@(x,y,u)x.*diff(u,2,1)'))
    N = ml.ml_add(N1, N2)
    EXACT = chebop2(ml.ml_anon((lambda x, y, u: ml.ml_add(ml.diff(u, 2, 2), ml.ml_times(x, ml.diff(u, 2, 1)))), '@(x,y,u)diff(u,2,2)+x.*diff(u,2,1)'))
    ERROR = ml.ml_sub(N, EXACT)
    err = 0
    C = ml.ml_getfield(ERROR, 'coeffs')
    for jj in ml.ml_iter(ml.ml_colon(1, ml.size(C, 1))):
        for kk in ml.ml_iter(ml.ml_colon(1, ml.size(C, 2))):
            err = ml.ml_add(err, ml.norm(ml.ml_cell_get(C, jj, kk)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(err), tol), 2)
    N1 = chebop2(ml.ml_anon((lambda x, y, u: ml.ml_times(y, ml.diff(u, 2, 2))), '@(x,y,u)y.*diff(u,2,2)'))
    N2 = chebop2(ml.ml_anon((lambda u: ml.diff(u, 2, 1)), '@(u)diff(u,2,1)'))
    N = ml.ml_add(N1, N2)
    EXACT = chebop2(ml.ml_anon((lambda x, y, u: ml.ml_add(ml.ml_times(y, ml.diff(u, 2, 2)), ml.diff(u, 2, 1))), '@(x,y,u)y.*diff(u,2,2)+diff(u,2,1)'))
    ERROR = ml.ml_sub(N, EXACT)
    err = 0
    C = ml.ml_getfield(ERROR, 'coeffs')
    for jj in ml.ml_iter(ml.ml_colon(1, ml.size(C, 1))):
        for kk in ml.ml_iter(ml.ml_colon(1, ml.size(C, 2))):
            err = ml.ml_add(err, ml.norm(ml.ml_cell_get(C, jj, kk)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(err), tol), 3)
    return pass_
