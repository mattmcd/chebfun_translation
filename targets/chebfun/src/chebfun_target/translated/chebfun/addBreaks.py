"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/addBreaks.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def addBreaks(f: Any = _UNSET, breaks: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, breaks, tol) if _a is not _UNSET])
    if breaks is not _UNSET:
        breaks = ml.ml_copy(breaks)
    if ml.ml_bool(ml.ml_eq(_nargin, 2)):
        tol = 0
    breaks = ml.unique(ml.ml_get(breaks, ml.ML_COLON))
    breaks = ml.ml_set_cow(breaks, ml.ml_empty(), ml.isinf(breaks))
    domain = ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.isfinite(ml.ml_getfield(f, 'domain')))
    breakTol = ml.max(ml.ml_mtimes(ml.ml_mtimes(100, ml.eps), ml.max(ml.min(ml.diff(domain)), 1)), tol)
    dist = ml.abs(ml.bsxfun(ml.ml_sub, breaks, domain))
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(dist))) and ml.ml_bool(ml.ml_not(ml.isempty(breakTol))))):
        breaks = ml.ml_set_cow(breaks, ml.ml_empty(), ml.any(ml.ml_lt(dist, breakTol), 2))
    if ml.ml_bool(ml.ml_not(ml.isempty(breaks))):
        dom = ml.unique(ml.ml_horzcat(ml.ml_getfield(f, 'domain'), ml.ml_transpose(breaks)))
        if ml.ml_bool(ml.ml_dispatch('isPeriodicTech', f)):
            f = chebfun(f)
        f = ml.ml_dispatch('restrict', f, dom)
    return f
