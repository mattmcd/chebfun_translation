"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_imag.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_imag(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'))
    g = chebfun3(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_add(ml.ml_add(x, ml.ml_power(y, 2)), ml.ml_power(z, 3)))), '@(x,y,z)sin(x+y.^2+z.^3)'))
    x = ml.linspace(ml.ml_neg(1), 1, 3)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, x)
    xx = _out_0
    yy = _out_1
    zz = _out_2
    h = ml.ml_add(f, ml.ml_mtimes(1j, g))
    fVals = ml.feval(h, xx, yy, zz)
    gVals = ml.feval(g, xx, yy, zz)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.imag(ml.ml_get(fVals, ml.ML_COLON)), ml.ml_get(gVals, ml.ML_COLON))), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.imag(h), g)), tol), 2)
    return pass_
