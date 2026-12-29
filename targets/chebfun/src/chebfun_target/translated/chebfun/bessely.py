"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/bessely.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def bessely(nu: Any = _UNSET, F: Any = _UNSET, scale: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (nu, F, scale, pref) if _a is not _UNSET])
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if ml.ml_bool(ml.ml_lt(_nargin, 4)):
        pref = chebfunpref()
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        scale = 0
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
        F = ml.ml_set_cow(F, columnBessely(nu, ml.ml_get(F, k), scale, pref), k)
    return F

def columnBessely(nu: Any = _UNSET, f: Any = _UNSET, scale: Any = _UNSET, pref: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    r = ml.roots(f, 'nojump', 'nozerofun')
    if ml.ml_bool(ml.ml_gt(ml.numel(r), 0)):
        ml.error('CHEBFUN:CHEBFUN:bessely:zero', 'F has roots in its domain.')
    g = ml.compose(f, (lambda nu=nu: (lambda x: ml.bessely(nu, x)))(), pref)
    if ml.ml_bool(ml.ml_eq(scale, 1)):
        scl = ml.exp(ml.ml_neg(ml.abs(ml.imag(f))))
        g = ml.ml_times(scl, g)
    return g
