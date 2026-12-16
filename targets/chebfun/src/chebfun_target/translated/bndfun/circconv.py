"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@bndfun/circconv.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def circconv(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    rescaleFactor = ml.ml_mtimes(0.5, ml.diff(ml.ml_getfield(f, 'domain')))
    out = ml.ml_mtimes(ml.ml_dispatch('circconv', ml.ml_getfield(f, 'onefun'), ml.ml_getfield(g, 'onefun')), rescaleFactor)
    return out
