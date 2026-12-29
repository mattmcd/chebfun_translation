"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_empty.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_empty(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    pass_ = 1
    F = chebfun2v()
    try:
        ml.conj(F)
        ml.cross(F, F)
        ml.ml_transpose(F)
        ml.ml_dispatch('curl', F)
        ml.ml_dispatch('divergence', F)
        ml.dot(F, F)
        ml.ml_get(F, 1, 1)
        ml.imag(F)
        ml.isempty(F)
        ml.ml_dispatch('laplacian', F)
        ml.ml_sub(F, F)
        ml.ml_times(F, F)
        ml.norm(F)
        ml.ml_add(F, F)
        ml.ml_power(F, 2)
        ml.real(F)
        ml.roots(F)
        ml.ml_mtimes(F, F)
        ml.ml_ctranspose(F)
    except Exception:
        pass_ = 0
    return pass_
