"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_coefficients.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpoly = LazySymbol('chebfun_target.translated.chebpoly', 'chebpoly')
chebpts3 = LazySymbol('chebfun_nd.translated.chebpts3', 'chebpts3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_coefficients(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    X = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    kind = 2
    if ml.ml_bool(ml.isa(pref.tech(), 'chebtech2')):
        kind = 2
    elif ml.ml_bool(ml.isa(pref.tech(), 'chebtech1')):
        kind = 1
    n = 10
    f = chebpoly(n)
    g = chebpoly(n)
    h = chebpoly(n)
    k = chebfun3((lambda f=f, g=g, h=h: ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_get(f, x), ml.ml_get(g, y)), ml.ml_get(h, z))), '@(x,y,z)f(x).*g(y).*h(z)'))())
    X = ml.ml_dispatch('chebcoeffs3', k)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(X, ml.ml_add(n, 1), ml.ml_add(n, 1), ml.ml_add(n, 1)), 1)), tol), 1)
    X = ml.ml_set_cow(X, ml.ml_sub(ml.ml_get(X, ml.ml_add(n, 1), ml.ml_add(n, 1), ml.ml_add(n, 1)), 1), ml.ml_add(n, 1), ml.ml_add(n, 1), ml.ml_add(n, 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_get(X, ml.ML_COLON)), tol), 2)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_add(ml.ml_add(x, y), z))), '@(x,y,z)cos(x+y+z)'))
    lenCols = ml.length(ml.ml_getfield(f, 'cols'))
    lenRows = ml.length(ml.ml_getfield(f, 'rows'))
    lenTubes = ml.length(ml.ml_getfield(f, 'tubes'))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpts3, lenCols, lenRows, lenTubes, ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1), kind)
    xx = _out_0
    yy = _out_1
    zz = _out_2
    vals = ml.ml_get(f, xx, yy, zz)
    X = chebfun3.coeffs2vals(ml.ml_dispatch('chebcoeffs3', f))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(X, ml.ML_COLON), ml.ml_get(vals, ml.ML_COLON))), tol), 3)
    return pass_
