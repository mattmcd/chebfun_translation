"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/roots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def roots(f: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    out = ml.ml_empty()
    tol = ml.eps
    if ml.ml_bool(ml.isempty(f)):
        out = ml.ml_empty()
        return out
    out = ml.roots(ml.ml_getfield(f, 'smoothPart'), *(varargin[0] if varargin else ()))
    anyRoots = ml.ml_not(ml.isempty(out))
    if ml.ml_bool(ml.ml_gt(ml.ml_get(ml.ml_getfield(f, 'exponents', False), 1), 0)):
        if ml.ml_bool(anyRoots):
            if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_add(1, ml.ml_get(out, 1))), tol)):
                out = ml.ml_set_cow(out, ml.ml_neg(1), 1)
            else:
                out = ml.ml_vertcat(ml.ml_neg(1), out)
        else:
            out = ml.ml_neg(1)
    if ml.ml_bool(ml.ml_gt(ml.ml_get(ml.ml_getfield(f, 'exponents', False), 2), 0)):
        if ml.ml_bool(anyRoots):
            if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(1, ml.ml_get(out, ml.ml_end(out, 0, 1)))), tol)):
                out = ml.ml_set_cow(out, 1, ml.ml_end(out, 0, 1))
            else:
                out = ml.ml_vertcat(out, 1)
        else:
            out = ml.ml_vertcat(out, 1)
    return out
