"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/sameDeltaLocs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sameDeltaLocs(f: Any = _UNSET, g: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, g, tol) if _a is not _UNSET])
        varargout = ml.ml_cell()
        idx1 = ml.ml_empty()
        idx2 = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
            if ml.ml_bool(ml.ml_eq(_nargout, 2)):
                varargout = ml.ml_cell_set(varargout, ml.ml_empty(), 1)
                varargout = ml.ml_cell_set(varargout, ml.ml_empty(), 2)
            else:
                varargout = ml.ml_cell_set(varargout, ml.ml_empty(), 1)
            return ml.ml_unpack_varargout(varargout, _nargout)
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            pref = chebfunpref()
            tol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'proximityTol')
        loc1 = ml.ml_getfield(f, 'deltaLoc')
        idx1 = ml.zeros(ml.size(loc1))
        loc2 = ml.ml_getfield(g, 'deltaLoc')
        idx2 = ml.zeros(ml.size(loc2))
        for i in ml.ml_iter(ml.ml_colon(1, ml.length(loc1))):
            for j in ml.ml_iter(ml.ml_colon(1, ml.length(loc2))):
                p = (ml.ml_bool(ml.ml_eq(ml.ml_get(loc1, i), 0)) and ml.ml_bool(ml.ml_eq(ml.ml_get(loc2, j), 0)))
                maxLoc = ml.max(ml.abs(ml.ml_horzcat(ml.ml_get(loc1, i), ml.ml_get(loc2, j))))
                p = ml.ml_or(p, ml.ml_lt(ml.ml_mrdivide(ml.abs(ml.ml_sub(ml.ml_get(loc1, i), ml.ml_get(loc2, j))), maxLoc), tol))
                if ml.ml_bool(p):
                    idx1 = ml.ml_set_cow(idx1, 1, i)
                    idx2 = ml.ml_set_cow(idx2, 1, j)
        idx1 = ml.logical(idx1)
        idx2 = ml.logical(idx2)
        if ml.ml_bool(ml.ml_eq(_nargout, 2)):
            varargout = ml.ml_cell_set(varargout, idx1, 1)
            varargout = ml.ml_cell_set(varargout, idx2, 2)
        else:
            varargout = ml.ml_cell_set(varargout, idx1, 1)
        return ml.ml_unpack_varargout(varargout, _nargout)
