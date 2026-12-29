"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/numIntersect.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def numIntersect(V: Any = _UNSET, W: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (V, W, tol) if _a is not _UNSET])
        x = ml.ml_empty()
        idxV = ml.ml_empty()
        idxW = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(tol)))):
            pref = chebfunpref()
            tol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'proximityTol')
        V = ml.ml_get(V, ml.ML_COLON)
        W = ml.ml_get(W, ml.ML_COLON)
        m = ml.min(ml.length(V), ml.length(W))
        x = ml.zeros(1, m)
        idxV = ml.zeros(1, m)
        idxW = ml.zeros(1, m)
        k = 0
        for i in ml.ml_iter(ml.ml_colon(1, ml.length(V))):
            absVi = ml.abs(ml.ml_get(V, i))
            for j in ml.ml_iter(ml.ml_colon(1, ml.length(W))):
                absWj = ml.abs(ml.ml_get(W, j))
                if ml.ml_bool(ml.ml_eq(ml.ml_get(V, i), ml.ml_get(W, j))):
                    x = ml.ml_set_cow(x, ml.ml_get(V, i), ml.ml_add(k, 1))
                    idxV = ml.ml_set_cow(idxV, i, ml.ml_add(k, 1))
                    idxW = ml.ml_set_cow(idxW, j, ml.ml_add(k, 1))
                    k = ml.ml_add(k, 1)
                elif ml.ml_bool(ml.ml_lt(ml.ml_mrdivide(ml.abs(ml.ml_sub(ml.ml_get(V, i), ml.ml_get(W, j))), ml.max(absWj, absVi)), tol)):
                    x = ml.ml_set_cow(x, ml.ml_get(V, i), ml.ml_add(k, 1))
                    idxV = ml.ml_set_cow(idxV, i, ml.ml_add(k, 1))
                    idxW = ml.ml_set_cow(idxW, j, ml.ml_add(k, 1))
                    k = ml.ml_add(k, 1)
        if ml.ml_bool(ml.ml_eq(k, 0)):
            x = ml.ml_empty()
            idxV = ml.ml_empty()
            idxW = ml.ml_empty()
        else:
            x = ml.ml_get(x, ml.ml_colon(1, k))
            idxV = ml.ml_get(idxV, ml.ml_colon(1, k))
            idxW = ml.ml_get(idxW, ml.ml_colon(1, k))
        return ml.ml_return_n(_nargout, x, idxV, idxW)
