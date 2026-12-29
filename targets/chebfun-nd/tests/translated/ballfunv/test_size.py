"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfunv/test_size.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_size() -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        pass_ = ml.ml_empty()
        Vx = ballfun(ml.ml_anon((lambda x, y, z: 1), '@(x,y,z)1'))
        Vy = ballfun(ml.ml_anon((lambda x, y, z: 1), '@(x,y,z)1'))
        Vz = ballfun(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
        S = ml.ml_vertcat(ml.ml_horzcat(1, 1, 1), ml.ml_horzcat(1, 1, 1), ml.ml_horzcat(2, 3, 3))
        V = ballfunv(Vx, Vy, Vz)
        pass_ = ml.ml_set_cow(pass_, ml.isequal(S, ml.size(V)), 1)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_
