"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinopsphere/getCoeffs2ValsTransform.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def getCoeffs2ValsTransform(_unused_0: Any = _UNSET) -> Any:
    F = ml.ml_empty()
    F = ml.ml_anon((lambda u: ml.ml_transpose(trigtech.coeffs2vals(ml.ml_transpose(trigtech.coeffs2vals(ml.reshape(u, ml.sqrt(ml.length(u)), ml.sqrt(ml.length(u)))))))), "@(u)trigtech.coeffs2vals(trigtech.coeffs2vals(reshape(u,sqrt(length(u)),sqrt(length(u)))).').'")
    return F
