"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/nextpow2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def nextpow2(f: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, pref) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    g = ml.ml_empty()
    r = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        g = f
        return g
    elif ml.ml_bool(ml.ml_not(ml.isreal(f))):
        ml.error('CHEBFUN:CHEBFUN:nextpow2:complex', 'Input to NEXTPOW() must be real.')
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        pref = chebfunpref()
    if ml.ml_bool(ml.verLessThan('matlab', '7.10')):
        mynextpow2 = nextpow2Vectorized
    else:
        mynextpow2 = ml.nextpow2
    absf = ml.abs(f)
    mm = ml.minandmax(absf)
    pows = ml.ml_power(2, ml.ml_colon(ml.ml_get(mynextpow2, ml.min(ml.ml_get(mm, 1, ml.ML_COLON))), ml.ml_get(mynextpow2, ml.max(ml.ml_get(mm, 2, ml.ML_COLON)))))
    r = ml.ml_transpose(ml.ml_getfield(f, 'domain'))
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(pows))):
        rk = ml.roots(ml.ml_sub(absf, ml.ml_get(pows, k)))
        r = ml.ml_vertcat(r, ml.ml_get(rk, ml.ML_COLON))
    r = ml.unique(r)
    r = ml.ml_set_cow(r, ml.ml_empty(), ml.isnan(r))
    f = ml.ml_dispatch('addBreaks', f, ml.ml_transpose(r))
    pref = ml.ml_setfield(pref, 'extrapolate', ml.true)
    g = ml.compose(f, (lambda mynextpow2=mynextpow2: (lambda n: ml.ml_get(mynextpow2, n)))(), ml.ml_empty(), pref)
    g = ml.ml_dispatch('merge', g)
    return g

def nextpow2Vectorized(x: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    y = ml.zeros(ml.size(x))
    for n in ml.ml_iter(ml.ml_colon(1, ml.numel(x), 1)):
        y = ml.ml_set_cow(y, ml.nextpow2(ml.ml_get(x, n)), n)
    return y
