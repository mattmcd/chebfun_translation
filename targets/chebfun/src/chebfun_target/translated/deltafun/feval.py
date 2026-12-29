"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def feval(f: Any = _UNSET, x: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f, x) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    val = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        val = ml.ml_empty()
        return val
    elif ml.ml_bool(ml.isempty(x)):
        val = ml.zeros(ml.size(x))
        return val
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 2)) and ml.ml_bool(ml.ml_not(ml.isempty(varargin))))):
        val = ml.feval(ml.ml_getfield(f, 'funPart'), x, varargin)
        return val
    val = ml.feval(ml.ml_getfield(f, 'funPart'), x)
    pref = chebfunpref()
    proximityTol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'proximityTol')
    f = ml.ml_dispatch('simplifyDeltas', f)
    if ml.ml_bool(ml.isa(f, 'deltafun')):
        deltaLoc = ml.ml_getfield(f, 'deltaLoc')
        for i in ml.ml_iter(ml.ml_colon(1, ml.length(deltaLoc))):
            if ml.ml_bool(ml.ml_eq(ml.ml_get(deltaLoc, i), 0)):
                idx = ml.ml_lt(ml.abs(ml.ml_sub(x, ml.ml_get(deltaLoc, i))), proximityTol)
            else:
                idx = ml.ml_lt(ml.abs(ml.ml_rdivide(ml.ml_sub(x, ml.ml_get(deltaLoc, i)), ml.ml_get(deltaLoc, i))), proximityTol)
            if ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_get(ml.ml_getfield(f, 'deltaMag', False), 1, i)), 0)):
                val = ml.ml_set_cow(val, ml.ml_mtimes(ml.Inf, ml.sign(ml.ml_get(ml.ml_getfield(f, 'deltaMag', False), 1, i))), idx)
            else:
                val = ml.ml_set_cow(val, ml.NaN, idx)
    return val
