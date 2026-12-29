"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/airy.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def airy(K: Any = _UNSET, F: Any = _UNSET, scale: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (K, F, scale, pref) if _a is not _UNSET])
    if K is not _UNSET:
        K = ml.ml_copy(K)
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        F = K
        K = 0
        pref = chebfunpref()
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        scale = 0
        pref = chebfunpref()
    if ml.ml_bool(ml.ml_eq(_nargin, 3)):
        if ml.ml_bool(ml.isa(scale, 'chebfunpref')):
            pref = scale
            scale = 0
        else:
            pref = chebfunpref()
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
        F = ml.ml_set_cow(F, columnAiry(K, ml.ml_get(F, k), scale, pref), k)
    return F

def columnAiry(K: Any = _UNSET, f: Any = _UNSET, scale: Any = _UNSET, pref: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    g = ml.compose(f, (lambda K=K: (lambda x: ml.airy(K, x)))(), ml.ml_empty(), pref)
    if ml.ml_bool(ml.ml_eq(scale, 0)):
        pass
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(scale, 1)) and ml.ml_bool((ml.ml_bool(ml.ml_eq(K, 0)) or ml.ml_bool(ml.ml_eq(K, 1)))))):
        scl = ml.exp(ml.ml_mtimes(ml.ml_mrdivide(2, 3), ml.ml_power(f, ml.ml_mrdivide(3, 2))))
        g = ml.ml_times(scl, g)
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(scale, 1)) and ml.ml_bool((ml.ml_bool(ml.ml_eq(K, 2)) or ml.ml_bool(ml.ml_eq(K, 3)))))):
        scl = ml.exp(ml.ml_neg(ml.abs(ml.ml_mtimes(ml.ml_mrdivide(2, 3), ml.real(ml.ml_power(f, ml.ml_mrdivide(3, 2)))))))
        g = ml.ml_times(scl, g)
    else:
        ml.error('CHEBFUN:CHEBFUN:airy:params', 'Invalid parameter selection.')
    return g
