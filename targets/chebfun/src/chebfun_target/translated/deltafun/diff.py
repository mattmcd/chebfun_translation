"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/diff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diff(f: Any = _UNSET, k: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, k) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.isempty(f)):
        return f
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(k)))):
        k = 1
    elif ml.ml_bool(ml.ml_eq(k, 0)):
        return f
    f = ml.ml_setfield(f, 'funPart', ml.diff(ml.ml_getfield(f, 'funPart'), k))
    deltaMag = ml.ml_getfield(f, 'deltaMag')
    m = ml.size(deltaMag, 2)
    f = ml.ml_setfield(f, 'deltaMag', ml.ml_vertcat(ml.zeros(k, m), deltaMag))
    f = ml.ml_dispatch('simplifyDeltas', f)
    return f
