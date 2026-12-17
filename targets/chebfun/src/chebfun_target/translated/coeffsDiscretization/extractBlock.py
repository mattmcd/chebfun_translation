"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@coeffsDiscretization/extractBlock.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
opDiscretization = LazySymbol('chebfun_target.translated.opDiscretization._class', 'opDiscretization')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def extractBlock(disc: Any = _UNSET, j: Any = _UNSET, k: Any = _UNSET) -> Any:
    discjk = ml.ml_empty()
    discjk = opDiscretization.extractBlock(disc, j, k)
    discjk = ml.ml_setfield(discjk, 'coeffs', ml.ml_cell_get(ml.ml_getfield(disc, 'coeffs', False), j, k))
    discjk = ml.ml_setfield(discjk, 'outputSpace', ml.ml_get(ml.ml_getfield(disc, 'outputSpace', False), j))
    return discjk
