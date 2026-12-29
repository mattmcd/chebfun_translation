"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_imag.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_imag(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.sin(ml.ml_add(x, ml.ml_power(y, 2)))), '@(x,y)sin(x+y.^2)'))
    x = ml.linspace(ml.ml_neg(1), 1, 3)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x)
    xx = _out_0
    yy = _out_1
    h = ml.ml_add(f, ml.ml_mtimes(1j, g))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.imag(ml.feval(h, xx, yy)), ml.feval(g, xx, yy))), ml.ml_mtimes(10, tol)), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.imag(h), g)), tol), 2)
    return pass_
