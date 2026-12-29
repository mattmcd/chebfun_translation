"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/besselj.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def besselj(nu: Any = _UNSET, F: Any = _UNSET, scale: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (nu, F, scale, pref) if _a is not _UNSET])
    if F is not _UNSET:
        F = ml.ml_copy(F)
    H = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 4)):
        pref = chebfunpref()
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        scale = 0
    if ml.ml_bool(ml.any(ml.ml_not(ml.isreal(nu)))):
        ml.error('CHEBFUN:CHEBFUN:besselj:nu', 'The first argument of besselj must be a real-valued.')
    numCols = ml.ml_dispatch('numColumns', F)
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.numel(nu), 1)) and ml.ml_bool(ml.ml_gt(numCols, 1)))):
        ml.error('CHEBFUN:CHEBFUN:besselj:size', 'At least one of NU and F must be a scalar.')
    if ml.ml_bool(ml.ml_eq(ml.numel(nu), 1)):
        H = columnBesselj(nu, F, scale, pref)
    elif ml.ml_bool(ml.ml_eq(numCols, 1)):
        H = F
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(nu))):
            H = ml.ml_set_cow(H, columnBesselj(ml.ml_get(nu, k), F, scale, pref), k)
    return H

def columnBesselj(nu: Any = _UNSET, f: Any = _UNSET, scale: Any = _UNSET, pref: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    fnu = ml.ml_power(f, nu)
    g = ml.compose(f, (lambda nu=nu: (lambda x: h(nu, x)))(), pref)
    g = ml.ml_times(fnu, g)
    if ml.ml_bool(ml.ml_eq(scale, 1)):
        scl = ml.exp(ml.ml_neg(ml.abs(ml.imag(f))))
        g = ml.ml_times(scl, g)
    return g

def h(nu: Any = _UNSET, x: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    y = ml.ml_rdivide(ml.besselj(nu, x), ml.ml_power(x, nu))
    x0 = ml.ml_eq(x, 0)
    if ml.ml_bool(ml.any(x0)):
        y = ml.ml_set_cow(y, ml.ml_mrdivide(ml.ml_mpower(2, ml.ml_neg(nu)), ml.gamma(ml.ml_add(nu, 1))), x0)
    return y
