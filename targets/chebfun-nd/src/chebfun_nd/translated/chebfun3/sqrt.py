"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/sqrt.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from ._private.singleSignTest import singleSignTest as _priv_singleSignTest

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sqrt(f: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.isempty(f)):
        return f
    if ml.ml_bool(ml.isreal(f)):
        ss = _priv_singleSignTest(f)
        if ml.ml_bool(ml.ml_not(ss)):
            ml.error('CHEBFUN:CHEBFUN3:sqrt:notSmooth', 'Sign change detected. Unable to represent the result.')
    f = ml.compose(f, ml.sqrt)
    return f
