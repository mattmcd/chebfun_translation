"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/minus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated.chebtech.plus import plus
def uminus(obj: Any) -> Any:
    return ml.ml_neg(obj)

_UNSET: Any = object()

def minus(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    f = plus(f, uminus(g))
    return f
