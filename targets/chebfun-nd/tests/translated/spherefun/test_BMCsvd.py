"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_BMCsvd.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_BMCsvd() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y)), ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), z)))), '@(x,y,z)sin(pi*x.*y)+sin(pi*x.*z)'))
    s = ml.ml_dispatch('BMCsvd', f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_get(s, ml.ml_end(s, 0, 1)), ml.ml_mtimes(1e3, tol)), 1)
    g = ml.ml_mtimes(100, f)
    t = ml.ml_dispatch('BMCsvd', g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(s, ml.ml_mrdivide(t, 100))), tol), 2)
    return pass_
