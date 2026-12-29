"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3t/coeffs2vals.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3t = LazySymbol('chebfun_nd.translated.chebfun3t._class', 'chebfun3t')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def coeffs2vals(C: Any = _UNSET) -> Any:
    V = ml.ml_empty()
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, C)
    m = _out_0
    n = _out_1
    p = _out_2
    C1 = chebfun3t.unfold(C, 1)
    C1 = chebtech2.coeffs2vals(C1)
    C1 = chebfun3t.fold(C1, ml.ml_horzcat(m, n, p), 1, ml.ml_horzcat(2, 3))
    C2 = chebfun3t.unfold(C1, 2)
    C2 = chebtech2.coeffs2vals(C2)
    C2 = chebfun3t.fold(C2, ml.ml_horzcat(m, n, p), 2, ml.ml_horzcat(1, 3))
    C3 = chebfun3t.unfold(C2, 3)
    C3 = chebtech2.coeffs2vals(C3)
    V = chebfun3t.fold(C3, ml.ml_horzcat(m, n, p), 3, ml.ml_horzcat(1, 2))
    return V
