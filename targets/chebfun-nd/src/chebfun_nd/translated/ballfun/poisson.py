"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/poisson.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def poisson(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    u = ml.ml_empty()
    u = ml.ml_dispatch('helmholtz', ml.ml_cell_get(varargin, 1), 0, *ml.ml_as_csl(ml.ml_cell_get(varargin, ml.ml_colon(2, ml.ml_end(varargin, 0, 1)))))
    return u
