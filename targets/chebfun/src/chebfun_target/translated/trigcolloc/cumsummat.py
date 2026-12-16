"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigcolloc/cumsummat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
_root_cumsummat = LazySymbol('chebfun_target.translated.cumsummat', 'cumsummat')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cumsummat(N: Any = _UNSET) -> Any:
    Q = ml.ml_empty()
    ml.error('CHEBFUN:TRIGCOLLOC:cumsummat:notSupported', ml.ml_horzcat('Indefinite integration is currently not supported for ', 'TRIGCOLLOC discretization.\\nPlease consider using ', 'CHEBCOLLOC2 or ULTRAS discretization.'))
    return Q
