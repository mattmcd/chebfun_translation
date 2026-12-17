"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigspec/rhs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigspec = LazySymbol('chebfun_target.translated.trigspec._class', 'trigspec')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def rhs(disc: Any = _UNSET, f: Any = _UNSET) -> Any:
    b = ml.ml_empty()
    fDisc = ml.ml_empty()
    fDisc = trigspec(f, ml.ml_getfield(disc, 'dimension'), ml.ml_getfield(disc, 'domain'))
    fDisc = ml.ml_setfield(fDisc, 'outputSpace', ml.ml_getfield(disc, 'outputSpace'))
    b = ml.cell2mat(ml.ml_dispatch('instantiate', fDisc))
    return b
