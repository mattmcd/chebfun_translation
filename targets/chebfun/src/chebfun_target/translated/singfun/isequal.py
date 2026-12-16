"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/isequal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isequal(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    tol = ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'blowupPrefs'), 'exponentTol')
    if ml.ml_bool(ml.isa(f, 'smoothfun')):
        f = singfun.smoothFun2SingFun(f)
    if ml.ml_bool(ml.isa(g, 'smoothfun')):
        g = singfun.smoothFun2SingFun(g)
    out = (ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_getfield(f, 'exponents'), ml.ml_getfield(g, 'exponents'))), tol))) and ml.ml_bool(ml.isequal(ml.ml_getfield(f, 'smoothPart'), ml.ml_getfield(g, 'smoothPart'))))
    return out
