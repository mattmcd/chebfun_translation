"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/displayIVPinfo.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def displayIVPinfo(u: Any = _UNSET, isIVP: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    if ml.ml_bool(ml.isa(u, 'chebfun')):
        len_ = ml.length(u)
    else:
        len_ = ml.max(ml.cellfun(ml.length, ml.ml_getfield(u, 'blocks')))
    if ml.ml_bool(ml.ml_eq(isIVP, 1)):
        ml.fprintf('Initial value problem detected.\\n')
    else:
        ml.fprintf('Final value problem detected.\\n')
    ml.fprintf('Number of pieces of the solution: %i.\\n', ml.ml_sub(ml.length(ml.ml_getfield(u, 'domain')), 1))
    ml.fprintf('Total length of solution: %i.\\n', len_)
    return None
