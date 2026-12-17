"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigspec/toFunctionIn.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def toFunctionIn(disc: Any = _UNSET, coeffs: Any = _UNSET) -> Any:
    f = ml.ml_empty()
    fun = ml.ml_empty()
    dom = ml.ml_getfield(disc, 'domain')
    tech = trigtech(ml.ml_cell((ml.ml_empty(), coeffs)))
    fun = ml.ml_cell_set(fun, bndfun(tech, ml.struct('domain', dom)), 1)
    f = chebfun(fun)
    return f
