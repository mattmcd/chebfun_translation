"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/nchoosek.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def nchoosek(F: Any = _UNSET, G: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    F = ml.compose(F, (lambda f, g: ml.ml_rdivide(ml.gamma(ml.ml_add(f, 1)), ml.ml_times(ml.gamma(ml.ml_add(g, 1)), ml.gamma(ml.ml_add(ml.ml_sub(f, g), 1))))), G, *(varargin[0] if varargin else ()))
    return F
