"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/besselh.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def besselh(nu: Any = _UNSET, k: Any = _UNSET, F: Any = _UNSET, scale: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (nu, k, F, scale, pref) if _a is not _UNSET])
    if k is not _UNSET:
        k = ml.ml_copy(k)
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if ml.ml_bool(ml.ml_lt(_nargin, 5)):
        pref = chebfunpref()
    if ml.ml_bool(ml.ml_lt(_nargin, 4)):
        scale = 0
    if ml.ml_bool(ml.isa(k, 'chebfun')):
        if ml.ml_bool(ml.ml_eq(_nargin, 3)):
            scale = F
        F = k
        k = 1
    for j in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
        F = ml.ml_set_cow(F, columnBesselh(nu, k, ml.ml_get(F, j), scale, pref), j)
    return F

def columnBesselh(nu: Any = _UNSET, k: Any = _UNSET, f: Any = _UNSET, scale: Any = _UNSET, pref: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    r = ml.roots(f, 'nojump', 'nozerofun')
    if ml.ml_bool(ml.ml_gt(ml.numel(r), 0)):
        ml.error('CHEBFUN:CHEBFUN:besselh:zero', 'F has roots in its domain.')
    g = ml.compose(f, (lambda k=k, nu=nu: (lambda x: ml.besselh(nu, k, x)))(), pref)
    if ml.ml_bool(ml.ml_eq(scale, 1)):
        sgn = ml.ml_mpower(ml.ml_neg(1), k)
        scl = ml.exp(ml.ml_mtimes(ml.ml_mtimes(sgn, 1j), f))
        g = ml.ml_times(scl, g)
    return g
