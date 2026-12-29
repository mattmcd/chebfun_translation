"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfun/test_vscale.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_vscale() -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        pass_ = ml.ml_empty()
        tol = 1e-2
        f = ballfun(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
        v = ml.ml_dispatch('vscale', f)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, 1)), tol), 1)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_neg(ml.ml_power(x, 2))), '@(x,y,z)-x.^2'))
        v = ml.ml_dispatch('vscale', f)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, 1)), tol), 2)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(5, y)), '@(x,y,z)5*y'))
        v = ml.ml_dispatch('vscale', f)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, 5)), tol), 3)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_
