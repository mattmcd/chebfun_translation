"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_coefficients.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpoly = LazySymbol('chebfun_target.translated.chebpoly', 'chebpoly')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_coefficients(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    X = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    kind = 2
    if ml.ml_bool(ml.isa(pref.tech(), 'chebtech2')):
        kind = 2
    elif ml.ml_bool(ml.isa(pref.tech(), 'chebtech1')):
        kind = 1
    n = 10
    f = chebpoly(n)
    g = chebpoly(n)
    h = chebfun2((lambda f=f, g=g: ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_get(f, x), ml.ml_get(g, y))), '@(x,y)f(x).*g(y)'))())
    X = ml.ml_dispatch('chebcoeffs2', h)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(X, ml.ml_add(n, 1), ml.ml_add(n, 1)), 1)), tol), 1)
    X = ml.ml_set_cow(X, ml.ml_sub(ml.ml_get(X, ml.ml_add(n, 1), ml.ml_add(n, 1)), 1), ml.ml_add(n, 1), ml.ml_add(n, 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(X), tol), 2)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_add(x, y))), '@(x,y)cos(x+y)'))
    lenc = ml.length(ml.ml_getfield(f, 'cols'))
    lenr = ml.length(ml.ml_getfield(f, 'rows'))
    _out_0, _out_1 = ml.ml_call_nargout(2, chebfun2.chebpts2, lenc, lenr, ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1), kind)
    xx = _out_0
    yy = _out_1
    vals = ml.ml_get(f, xx, yy)
    X = chebfun2.coeffs2vals(ml.ml_dispatch('chebcoeffs2', f))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(X, vals)), tol), 3)
    return pass_
