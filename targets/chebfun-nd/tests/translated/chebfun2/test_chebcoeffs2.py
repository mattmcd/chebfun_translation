"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_chebcoeffs2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpoly = LazySymbol('chebfun_target.translated.chebpoly', 'chebpoly')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_chebcoeffs2(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    Exact = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    n = 10
    m = 8
    Tn = chebpoly(n)
    Tm = chebpoly(m)
    f = ml.ml_add(ml.ml_mtimes(Tn, ml.ml_ctranspose(Tn)), ml.ml_mtimes(Tm, ml.ml_ctranspose(Tn)))
    X = ml.ml_dispatch('chebcoeffs2', f)
    Exact = ml.zeros(ml.ml_add(n, 1))
    Exact = ml.ml_set_cow(Exact, 1, ml.ml_add(n, 1), ml.ml_add(n, 1))
    Exact = ml.ml_set_cow(Exact, 1, ml.ml_add(m, 1), ml.ml_add(n, 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(X, Exact)), tol), j)
    j = ml.ml_add(j, 1)
    Z = chebfun2.vals2coeffs(ml.ml_dispatch('chebpolyval2', f))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(Z, Exact)), tol), j)
    j = ml.ml_add(j, 1)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(x, y)), '@(x,y)x+y'))
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.size(ml.ml_dispatch('coeffs2', f, 2, 1)), ml.ml_horzcat(2, 1)), j)
    j = ml.ml_add(j, 1)
    return pass_
