"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_BMCsvd.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_BMCsvd() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(2e3, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_add(ml.sin(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(5, ml.pi), x), y)), ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, ml.ml_power(x, 2)), ml.cos(ml.ml_times(2, ml.ml_sub(y, 0.1))))))), '@(x,y)sin(5*pi*x.*y)+sin(pi*x.^2.*cos(2.*(y-.1)))'))
    s = ml.ml_dispatch('BMCsvd', f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_get(s, ml.ml_end(s, 0, 1)), ml.ml_mtimes(1e3, tol)), 1)
    g = ml.ml_mtimes(100, f)
    t = ml.ml_dispatch('BMCsvd', g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(s, ml.ml_mrdivide(t, 100))), tol), 2)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'BMCsvd', g)
    u = _out_0
    s = _out_1
    v = _out_2
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.sum(ml.ml_times(ml.ml_get(u, ml.ML_COLON, 2), ml.ml_get(u, ml.ML_COLON, 27))), ml.sum(ml.ml_times(ml.ml_get(u, ml.ML_COLON, 12), ml.ml_get(u, ml.ML_COLON, 7)))), ml.sum(ml.ml_times(ml.ml_get(v, ml.ML_COLON, 28), ml.ml_get(v, ml.ML_COLON, 21)))), ml.sum(ml.ml_times(ml.ml_get(v, ml.ML_COLON, 1), ml.ml_get(v, ml.ML_COLON, 2)))), ml.sum(ml.ml_times(ml.ml_get(u, ml.ML_COLON, 19), ml.ml_get(u, ml.ML_COLON, 19)))), ml.sum(ml.ml_times(ml.ml_get(v, ml.ML_COLON, 1), ml.ml_get(v, ml.ML_COLON, 1)))), 2)), tol), 3)
    return pass_
