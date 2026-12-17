"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ultraS/rhs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def rhs(disc: Any = _UNSET, f: Any = _UNSET) -> Any:
    b = ml.ml_empty()
    fDisc = ml.ml_empty()
    fDisc = ultraS(f, ml.ml_getfield(disc, 'dimension'), ml.ml_getfield(disc, 'domain'))
    fDisc = ml.ml_setfield(fDisc, 'outputSpace', ml.ml_getfield(disc, 'outputSpace'))
    b = ml.cell2mat(ml.ml_dispatch('instantiate', fDisc))
    L = ml.ml_getfield(disc, 'source')
    if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(L, 'constraint')))):
        b = ml.ml_vertcat(ml.ml_getfield(ml.ml_getfield(L, 'constraint'), 'values'), b)
    if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(L, 'continuity')))):
        b = ml.ml_vertcat(ml.ml_getfield(ml.ml_getfield(L, 'continuity'), 'values'), b)
    return b
