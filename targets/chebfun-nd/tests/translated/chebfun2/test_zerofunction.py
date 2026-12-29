"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_zerofunction.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_zerofunction(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = chebfun2(0)
    f = chebfun2(ml.ml_anon((lambda x: ml.ml_mtimes(0, x)), '@(x)0*x'))
    f = chebfun2(0, ml.ml_horzcat(ml.ml_neg(2), 2, ml.ml_neg(3), 3))
    f = chebfun2(0)
    g = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(ml.ml_add(g, f)), ml.norm(g))), tol), 1)
    v = ml.abs(ml.ml_get(f, ml.ml_mrdivide(ml.pi, 6), ml.ml_mrdivide(ml.pi, 6)))
    v = ml.ml_add(v, ml.abs(ml.length(f)))
    v = ml.ml_add(v, ml.abs(ml.rank(f)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(v, 1), 2)
    v = ml.abs(ml.norm(ml.sum(f)))
    v = ml.ml_add(v, ml.abs(ml.integral2(f)))
    v = ml.ml_add(v, ml.abs(ml.norm(ml.diff(f))))
    v = ml.ml_add(v, ml.abs(ml.norm(ml.diff(f, 1, 1))))
    v = ml.ml_add(v, ml.abs(ml.svd(f)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(v, 0), 3)
    r = ml.rand(10, 8)
    v = ml.ml_get(f, r, r)
    if ml.ml_bool(ml.all(ml.ml_eq(ml.size(v), ml.size(r)))):
        pass_ = ml.ml_set_cow(pass_, 1, 4)
    f = chebfun2(ml.zeros(5, 4))
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_dispatch('coeffs2', f), ml.zeros(5, 4))), 0), 5)
    f = chebfun2(0)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'coeffs2', f, 11, 13)
    C = _out_0
    D = _out_1
    R = _out_2
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(C, ml.zeros(11, 1))), 0)) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(D, 1)), 0)))) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(R, ml.zeros(13, 1))), 0))), 6)
    return pass_
