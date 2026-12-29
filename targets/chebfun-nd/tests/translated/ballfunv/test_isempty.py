"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfunv/test_isempty.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isempty() -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        pass_ = ml.ml_empty()
        v = ballfunv()
        pass_ = ml.ml_set_cow(pass_, ml.isempty(v), 1)
        f = ballfun(1)
        g = ballfun()
        v = ballfunv(f, g, f)
        pass_ = ml.ml_set_cow(pass_, ml.ml_not(ml.isempty(v)), 2)
        f = ballfun(1)
        v = ballfunv(f, f, f)
        pass_ = ml.ml_set_cow(pass_, ml.ml_not(ml.isempty(v)), 3)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_
