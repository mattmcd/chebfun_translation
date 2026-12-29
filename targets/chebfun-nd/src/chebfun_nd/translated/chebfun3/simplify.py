"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/simplify.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def simplify(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    if f is not _UNSET:
        f = ml.ml_copy(f)
    g = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        f = ml.ml_setfield(f, 'cols', ml.ml_dispatch('simplify', ml.ml_getfield(f, 'cols'), ml.ml_empty(), 'globaltol'))
        f = ml.ml_setfield(f, 'rows', ml.ml_dispatch('simplify', ml.ml_getfield(f, 'rows'), ml.ml_empty(), 'globaltol'))
        f = ml.ml_setfield(f, 'tubes', ml.ml_dispatch('simplify', ml.ml_getfield(f, 'tubes'), ml.ml_empty(), 'globaltol'))
        return f
    elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
        tol = ml.ml_cell_get(varargin, 1)
        f = ml.ml_setfield(f, 'cols', ml.ml_dispatch('simplify', ml.ml_getfield(f, 'cols'), tol, 'globaltol'))
        f = ml.ml_setfield(f, 'rows', ml.ml_dispatch('simplify', ml.ml_getfield(f, 'rows'), tol, 'globaltol'))
        f = ml.ml_setfield(f, 'tubes', ml.ml_dispatch('simplify', ml.ml_getfield(f, 'tubes'), tol, 'globaltol'))
        return f
    if ml.ml_bool(ml.ml_eq(_nargin, 3)):
        tol = ml.ml_cell_get(varargin, 1)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'hosvd', f)
        sv = _out_0
        F = _out_1
        tRankX = ml.find(ml.ml_gt(ml.ml_cell_get(sv, 1), tol), 1, 'last')
        tRankY = ml.find(ml.ml_gt(ml.ml_cell_get(sv, 2), tol), 1, 'last')
        tRankZ = ml.find(ml.ml_gt(ml.ml_cell_get(sv, 3), tol), 1, 'last')
        g = chebfun3()
        g = ml.ml_setfield(g, 'domain', ml.ml_getfield(F, 'domain'))
        g = ml.ml_setfield(g, 'cols', ml.ml_get(ml.ml_getfield(F, 'cols', False), ml.ML_COLON, ml.ml_colon(1, tRankX)))
        g = ml.ml_setfield(g, 'rows', ml.ml_get(ml.ml_getfield(F, 'rows', False), ml.ML_COLON, ml.ml_colon(1, tRankY)))
        g = ml.ml_setfield(g, 'tubes', ml.ml_get(ml.ml_getfield(F, 'tubes', False), ml.ML_COLON, ml.ml_colon(1, tRankZ)))
        g = ml.ml_setfield(g, 'core', ml.ml_get(ml.ml_getfield(F, 'core', False), ml.ml_colon(1, tRankX), ml.ml_colon(1, tRankY), ml.ml_colon(1, tRankZ)))
        f = g
    return f
