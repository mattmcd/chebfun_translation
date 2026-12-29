"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/extractPole.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def extractPole(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if f is not _UNSET:
            f = ml.ml_copy(f)
        h = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(f))) and ml.ml_bool(ml.ml_getfield(f, 'nonZeroPoles')))):
            h = f
            h = ml.ml_setfield(h, 'cols', ml.ml_get(ml.ml_getfield(f, 'cols', False), ml.ML_COLON, 1))
            h = ml.ml_setfield(h, 'rows', ml.ml_get(ml.ml_getfield(f, 'rows', False), ml.ML_COLON, 1))
            h = ml.ml_setfield(h, 'pivotValues', ml.ml_get(ml.ml_getfield(f, 'pivotValues', False), 1))
            h = ml.ml_setfield(h, 'idxPlus', 1)
            h = ml.ml_setfield(h, 'idxMinus', ml.ml_empty())
            h = ml.ml_setfield(h, 'pivotLocations', ml.ml_get(ml.ml_getfield(f, 'pivotLocations', False), 1, ml.ML_COLON))
            if ml.ml_bool(ml.ml_gt(ml.size(ml.ml_getfield(f, 'cols'), 2), 1)):
                f = ml.ml_setfield(f, 'cols', ml.ml_get(ml.ml_getfield(f, 'cols', False), ml.ML_COLON, ml.ml_colon(2, ml.ml_end(ml.ml_getfield(f, 'cols', False), 1, 2))))
                f = ml.ml_setfield(f, 'rows', ml.ml_get(ml.ml_getfield(f, 'rows', False), ml.ML_COLON, ml.ml_colon(2, ml.ml_end(ml.ml_getfield(f, 'rows', False), 1, 2))))
            else:
                f = ml.ml_setfield(f, 'cols', ml.ml_empty())
                f = ml.ml_setfield(f, 'rows', ml.ml_empty())
            f = ml.ml_setfield(f, 'pivotValues', ml.ml_get(ml.ml_getfield(f, 'pivotValues', False), ml.ml_colon(2, ml.ml_end(ml.ml_getfield(f, 'pivotValues', False), 0, 1))))
            f = ml.ml_setfield(f, 'idxPlus', ml.ml_sub(ml.ml_get(ml.ml_getfield(f, 'idxPlus', False), ml.ml_colon(2, ml.ml_end(ml.ml_getfield(f, 'idxPlus', False), 0, 1))), 1))
            f = ml.ml_setfield(f, 'idxMinus', ml.ml_sub(ml.ml_getfield(f, 'idxMinus'), 1))
            f = ml.ml_setfield(f, 'pivotLocations', ml.ml_get(ml.ml_getfield(f, 'pivotLocations', False), ml.ml_colon(2, ml.ml_end(ml.ml_getfield(f, 'pivotLocations', False), 0, 2)), ml.ML_COLON))
            f = ml.ml_setfield(f, 'nonZeroPoles', 0)
        else:
            h = spherefun(ml.ml_empty())
        return ml.ml_return_n(_nargout, f, h)
