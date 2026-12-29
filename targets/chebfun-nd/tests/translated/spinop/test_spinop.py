"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spinop/test_spinop.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spinop = LazySymbol('chebfun_nd.translated.spinop._class', 'spinop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_spinop() -> Any:
    pass_ = ml.ml_empty()
    S = spinop('ks')
    L = ml.ml_getfield(S, 'lin')
    pass_ = ml.ml_set_cow(pass_, ml.strcmpi(ml.func2str(L), '@(u)-diff(u,2)-diff(u,4)'), 1)
    dom = ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi))
    tspan = ml.ml_horzcat(0, 1)
    S = spinop(dom, tspan)
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_getfield(S, 'domain'), dom), 2)
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_getfield(S, 'tspan'), tspan), 3)
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_get(ml.ml_getfield(S, 'domain', False), 2), ml.ml_mtimes(2, ml.pi)), 4)
    return pass_
