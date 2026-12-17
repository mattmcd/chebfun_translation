"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigspec/mult.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
trigspec = LazySymbol('chebfun_target.translated.trigspec._class', 'trigspec')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mult(disc: Any = _UNSET, f: Any = _UNSET) -> Any:
    M = ml.ml_empty()
    n = ml.ml_getfield(disc, 'dimension')
    dom = ml.ml_getfield(disc, 'domain')
    f = chebfun(f, dom, 'periodic', ml.length(f))
    f = ml.ml_dispatch('simplify', f)
    M = trigspec.multmat(n, f)
    return M
