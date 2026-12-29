"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3t/vals2coeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3t = LazySymbol('chebfun_nd.translated.chebfun3t._class', 'chebfun3t')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vals2coeffs(F: Any = _UNSET) -> Any:
    coeffs3D = ml.ml_empty()
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, F)
    m = _out_0
    n = _out_1
    p = _out_2
    F1 = chebfun3t.unfold(F, 1)
    F1 = chebtech2.vals2coeffs(F1)
    F1 = chebfun3t.fold(F1, ml.ml_horzcat(m, n, p), 1, ml.ml_horzcat(2, 3))
    F2 = chebfun3t.unfold(F1, 2)
    F2 = chebtech2.vals2coeffs(F2)
    F2 = chebfun3t.fold(F2, ml.ml_horzcat(m, n, p), 2, ml.ml_horzcat(1, 3))
    F3 = chebfun3t.unfold(F2, 3)
    F3 = chebtech2.vals2coeffs(F3)
    coeffs3D = chebfun3t.fold(F3, ml.ml_horzcat(m, n, p), 3, ml.ml_horzcat(1, 2))
    return coeffs3D
