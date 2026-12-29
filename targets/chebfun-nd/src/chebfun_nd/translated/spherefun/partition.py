"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/partition.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def partition(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if f is not _UNSET:
            f = ml.ml_copy(f)
        fp = ml.ml_empty()
        fm = ml.ml_empty()
        if ml.ml_bool(ml.ml_not(ml.isa(f, 'spherefun'))):
            ml.error('SPHEREFUN:partition:unknown', ml.ml_horzcat('Undefined function ', "partition' for input argument of type %s."), ml.class_(f))
        if ml.ml_bool(ml.isempty(f)):
            fp = spherefun()
            fm = spherefun()
            return ml.ml_return_n(_nargout, fp, fm)
        id = ml.ml_getfield(f, 'idxPlus')
        if ml.ml_bool(ml.isempty(id)):
            fp = spherefun()
        else:
            fp = f
            fp = ml.ml_setfield(fp, 'cols', ml.ml_get(ml.ml_getfield(fp, 'cols', False), ml.ML_COLON, id))
            fp = ml.ml_setfield(fp, 'rows', ml.ml_get(ml.ml_getfield(fp, 'rows', False), ml.ML_COLON, id))
            fp = ml.ml_setfield(fp, 'pivotValues', ml.ml_get(ml.ml_getfield(fp, 'pivotValues', False), id))
            fp = ml.ml_setfield(fp, 'pivotLocations', ml.ml_get(ml.ml_getfield(fp, 'pivotLocations', False), id, ml.ML_COLON))
            fp = ml.ml_setfield(fp, 'idxPlus', ml.ml_colon(1, ml.length(id)))
            fp = ml.ml_setfield(fp, 'idxMinus', ml.ml_empty())
        id = ml.ml_getfield(f, 'idxMinus')
        if ml.ml_bool(ml.isempty(id)):
            fm = spherefun()
        else:
            fm = f
            fm = ml.ml_setfield(fm, 'cols', ml.ml_get(ml.ml_getfield(fm, 'cols', False), ml.ML_COLON, id))
            fm = ml.ml_setfield(fm, 'rows', ml.ml_get(ml.ml_getfield(fm, 'rows', False), ml.ML_COLON, id))
            fm = ml.ml_setfield(fm, 'pivotValues', ml.ml_get(ml.ml_getfield(fm, 'pivotValues', False), id))
            fm = ml.ml_setfield(fm, 'pivotLocations', ml.ml_get(ml.ml_getfield(fm, 'pivotLocations', False), id, ml.ML_COLON))
            fm = ml.ml_setfield(fm, 'idxMinus', ml.ml_colon(1, ml.length(id)))
            fm = ml.ml_setfield(fm, 'idxPlus', ml.ml_empty())
            fm = ml.ml_setfield(fm, 'nonZeroPoles', 0)
        return ml.ml_return_n(_nargout, fp, fm)
