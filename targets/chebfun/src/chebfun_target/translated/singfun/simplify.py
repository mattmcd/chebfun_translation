"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/simplify.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def simplify(f: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, tol) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.ml_eq(_nargin, 2)):
        f = ml.ml_setfield(f, 'smoothPart', ml.ml_dispatch('simplify', ml.ml_getfield(f, 'smoothPart'), tol))
    elif ml.ml_bool(ml.ml_eq(_nargin, 1)):
        f = ml.ml_setfield(f, 'smoothPart', ml.ml_dispatch('simplify', ml.ml_getfield(f, 'smoothPart')))
    f = ml.ml_dispatch('simplifyExponents', f)
    return f
