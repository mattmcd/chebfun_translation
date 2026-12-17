"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@linop/addContinuity.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def addContinuity(L: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    if L is not _UNSET:
        L = ml.ml_copy(L)
    L = ml.ml_setfield(L, 'continuity', ml.ml_dispatch('append', ml.ml_getfield(L, 'continuity'), *(varargin[0] if varargin else ())))
    n1 = ml.length(ml.ml_getfield(L, 'domain'))
    F = ml.ml_getfield(ml.ml_getfield(L, 'continuity'), 'functional')
    n2 = ml.length(ml.ml_getfield(F, 'domain'))
    if ml.ml_bool(ml.ml_ne(n1, n2)):
        L = ml.ml_setfield(L, 'domain', domain.merge(ml.ml_getfield(L, 'domain'), ml.ml_getfield(F, 'domain')))
    return L
