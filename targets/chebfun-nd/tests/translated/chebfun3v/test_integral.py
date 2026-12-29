"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3v/test_integral.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
cheb = LazySymbol('chebfun_nd.cheb', 'cheb')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_integral(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    _out_0, _out_1, _out_2 = ml.ml_getfield(cheb, 'xyz')
    x = _out_0
    y = _out_1
    z = _out_2
    F = ml.ml_vertcat(ml.ml_times(ml.ml_times(ml.ml_mtimes(8, ml.ml_power(x, 2)), y), z), ml.ml_mtimes(5, z), ml.ml_times(ml.ml_mtimes(ml.ml_neg(4), x), y))
    curve = chebfun(ml.ml_anon((lambda t: ml.ml_horzcat(t, ml.ml_power(t, 2), ml.ml_power(t, 3))), '@(t)[t,t.^2,t.^3]'), ml.ml_horzcat(0, 1))
    exact = 1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.integral(F, curve), exact)), tol), 1)
    dom = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, 0, ml.ml_mtimes(4, ml.ml_mpower(ml.pi, 2)))
    x = chebfun3(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), dom)
    y = chebfun3(ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'), dom)
    z = chebfun3(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'), dom)
    F = ml.ml_vertcat(y, x, z)
    curve = chebfun(ml.ml_anon((lambda t: ml.ml_horzcat(ml.cos(t), ml.sin(t), ml.ml_power(t, 2))), '@(t)[cos(t),sin(t),t.^2]'), ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi)))
    exact = ml.ml_mtimes(8, ml.ml_mpower(ml.pi, 4))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_mrdivide(ml.abs(ml.ml_sub(ml.integral(F, curve), exact)), exact), tol), 2)
    return pass_
