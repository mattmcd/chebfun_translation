"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/fracDiff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
quasimatrix = LazySymbol('chebfun_target.translated.quasimatrix', 'quasimatrix')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fracDiff(f: Any = _UNSET, mu: Any = _UNSET, type: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, mu, type) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        type = 'RL'
    n = ml.ceil(mu)
    if ml.ml_bool(ml.ml_eq(n, mu)):
        f = ml.diff(f, n)
        return f
    if ml.ml_bool(ml.ml_gt(ml.numel(f), 0)):
        f = quasimatrix(f)
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
            f = ml.ml_set_cow(f, fracDiffcol(ml.ml_get(f, k), mu, type), k)
    else:
        f = fracDiffcol(f, mu, type)
    return f

def fracDiffcol(f: Any = _UNSET, mu: Any = _UNSET, type: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.ml_gt(ml.numel(ml.ml_getfield(ml.ml_get(f, 1), 'funs')), 1)):
        ml.error('CHEBFUN:CHEBFUN:fracDiff:breakpoints', 'FRACDIFF does not currently support piecewise functions.')
    n = ml.ceil(mu)
    if ml.ml_bool(ml.strcmpi(type, 'Caputo')):
        f = ml.diff(f, n)
        f = ml.ml_dispatch('fracInt', f, ml.ml_sub(n, mu))
    else:
        f = ml.ml_dispatch('fracInt', f, ml.ml_sub(n, mu))
        f = ml.diff(f, n)
    return f
