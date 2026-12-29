"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_trigs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_trigs(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = ml.ml_cell((ml.cos, ml.sin, ml.tan, ml.cosh, ml.sinh, ml.tanh, ml.tand))
    g = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(x, ml.ml_power(y, 2)), ml.ml_power(z, 3))), '@(x,y,z)x.*y.^2.*z.^3'))
    for jj in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
        h = ml.ml_get(ml.ml_cell_get(f, jj), g)
        exact = chebfun3((lambda f=f, jj=jj: ml.ml_anon((lambda x, y, z: ml.ml_get(ml.ml_cell_get(f, jj), ml.ml_times(ml.ml_times(x, ml.ml_power(y, 2)), ml.ml_power(z, 3)))), '@(x,y,z)f{jj}(x.*y.^2.*z.^3)'))())
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h, exact)), tol), jj)
    return pass_
