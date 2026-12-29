"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spinopsphere/test_spinopsphere.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spinopsphere = LazySymbol('chebfun_nd.translated.spinopsphere._class', 'spinopsphere')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_spinopsphere() -> Any:
    pass_ = ml.ml_empty()
    S = spinopsphere('GL')
    N = ml.ml_getfield(S, 'nonlin')
    pass_ = ml.ml_set_cow(pass_, ml.strcmpi(ml.func2str(N), '@(u)u-(1+1.5i)*u.*(abs(u).^2)'), 1)
    tspan = ml.ml_horzcat(0, 1)
    S = spinopsphere(tspan)
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_getfield(S, 'tspan'), tspan), 2)
    return pass_
