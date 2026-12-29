"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_syntax.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_syntax(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e5, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    D = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1), ml.ml_horzcat(ml.ml_neg(1), 1, 1, 2))
    for jj in ml.ml_iter(ml.ml_colon(1, ml.size(D, 1))):
        f = ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(x), ml.sin(ml.ml_times(x, y)))), '@(x,y)cos(x)+sin(x.*y)')
        g = ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)')
        fcheb = chebfun2(f, ml.ml_get(D, jj, ml.ML_COLON))
        gcheb = chebfun2(g, ml.ml_get(D, jj, ml.ML_COLON))
        F1 = chebfun2v(f, g, ml.ml_get(D, jj, ml.ML_COLON))
        F2 = chebfun2v(ml.ml_cell((f,), (g,)), ml.ml_get(D, jj, ml.ML_COLON))
        F3 = chebfun2v(fcheb, gcheb)
        F4 = chebfun2v(fcheb, gcheb, ml.ml_get(D, jj, ml.ML_COLON))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F1, F2)), tol), 1, jj)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F2, F3)), tol), 2, jj)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F3, F4)), tol), 3, jj)
    return pass_
