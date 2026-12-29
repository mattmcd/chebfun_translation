"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_chebpolyval2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpoly = LazySymbol('chebfun_target.translated.chebpoly', 'chebpoly')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_chebpolyval2() -> Any:
    _nargin = 0
    pass_ = ml.ml_empty()
    C = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    kind = 2
    if ml.ml_bool(ml.isa(pref.tech(), 'chebtech2')):
        kind = 2
    elif ml.ml_bool(ml.isa(pref.tech(), 'chebtech1')):
        kind = 1
    n = 20
    T = chebpoly(n)
    N = ml.ml_mtimes(5, n)
    _out_0, _out_1 = ml.ml_call_nargout(2, chebfun2.chebpts2, N, N, ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1), kind)
    xx = _out_0
    yy = _out_1
    A = ml.ml_times(ml.ml_get(T, xx), ml.ml_get(T, yy))
    C = ml.zeros(N)
    C = ml.ml_set_cow(C, 1, ml.ml_add(n, 1), ml.ml_add(n, 1))
    X = chebfun2.coeffs2vals(C)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(A, X)), ml.ml_mtimes(100, tol)), 1)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_add(ml.cos(ml.ml_times(x, y)), ml.sin(x)), ml.exp(y))), '@(x,y)cos(x.*y)+sin(x)+exp(y)'))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'chebpolyval2', f)
    A1 = _out_0
    A2 = _out_1
    A3 = _out_2
    X = ml.ml_dispatch('chebpolyval2', f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(X, ml.ml_mtimes(ml.ml_mtimes(A1, A2), ml.ml_transpose(A3)))), tol), 2)
    A = ml.rand(3, 4)
    f = chebfun2(A)
    B = ml.ml_dispatch('chebpolyval2', f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(A, B)), tol), 3)
    return pass_
