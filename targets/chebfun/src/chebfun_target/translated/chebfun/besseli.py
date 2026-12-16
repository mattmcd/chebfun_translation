"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/besseli.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def besseli(nu: Any = _UNSET, f: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    g = ml.ml_empty()
    scl = ml.ml_power(1j, ml.ml_neg(nu))
    g = ml.ml_mtimes(scl, ml.besselj(nu, ml.ml_mtimes(1j, f), *(varargin[0] if varargin else ())))
    return g
