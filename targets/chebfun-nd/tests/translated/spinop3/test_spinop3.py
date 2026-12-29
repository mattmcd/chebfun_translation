"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spinop3/test_spinop3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spinop3 = LazySymbol('chebfun_nd.translated.spinop3._class', 'spinop3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_spinop3() -> Any:
    pass_ = ml.ml_empty()
    S = spinop3('GL')
    N = ml.ml_getfield(S, 'nonlin')
    pass_ = ml.ml_set_cow(pass_, ml.strcmpi(ml.func2str(N), '@(u)u-(1+1.5i)*u.*(abs(u).^2)'), 1)
    dom = ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi), 0, ml.ml_mtimes(2, ml.pi), 0, ml.ml_mtimes(2, ml.pi))
    tspan = ml.ml_horzcat(0, 1)
    S = spinop3(dom, tspan)
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_getfield(S, 'domain'), dom), 2)
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_getfield(S, 'tspan'), tspan), 3)
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_get(ml.ml_getfield(S, 'domain', False), ml.ml_horzcat(2, 4, 6)), ml.ml_horzcat(ml.ml_mtimes(2, ml.pi), ml.ml_mtimes(2, ml.pi), ml.ml_mtimes(2, ml.pi))), 4)
    return pass_
