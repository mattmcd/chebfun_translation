"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/addBreaksAtRoots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def addBreaksAtRoots(f: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, tol) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        tol = 0
    elif ml.ml_bool(ml.isa(tol, 'chebfunpref')):
        tol = ml.ml_getfield(ml.ml_getfield(tol, 'techPrefs'), 'chebfuneps')
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
        f = ml.ml_set_cow(f, columnAddBreaksAtRoots(ml.ml_get(f, k), tol), k)
    return f

def columnAddBreaksAtRoots(f: Any = _UNSET, tol: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'getRootsForBreaks', f, tol)
    rBreaks = _out_0
    rAll = _out_1
    if ml.ml_bool(ml.ml_not(ml.isempty(rBreaks))):
        oldDomain = ml.ml_getfield(f, 'domain')
        f = ml.ml_dispatch('addBreaks', f, rBreaks, tol)
        if ml.ml_bool(ml.ml_not(ml.isequal(ml.ml_getfield(f, 'domain'), oldDomain))):
            for k in ml.ml_iter(ml.ml_colon(1, ml.min(ml.size(f)))):
                _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'pointValues'), 0, ml.ismember(ml.ml_getfield(f, 'domain'), ml.ml_get(rAll, ml.ML_COLON, k)), k, ml.ML_COLON)
                f = ml.ml_setfield(f, 'pointValues', _nested_tmp)
    return f
