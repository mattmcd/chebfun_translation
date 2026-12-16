"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/size.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def size(f: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, dim) if _a is not _UNSET])
        varargout = ml.ml_cell()
        infDim = ml.inf
        numCols = ml.ml_dispatch('numColumns', f)
        if ml.ml_bool(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')):
            tmp = infDim
            infDim = numCols
            numCols = tmp
        if ml.ml_bool(ml.ml_lt(_nargout, 2)):
            if ml.ml_bool(ml.ml_eq(_nargin, 1)):
                varargout = ml.ml_cell_set(varargout, ml.ml_horzcat(infDim, numCols), 1)
            elif ml.ml_bool(ml.ml_eq(dim, 1)):
                varargout = ml.ml_cell_set(varargout, infDim, 1)
            elif ml.ml_bool(ml.ml_eq(dim, 2)):
                varargout = ml.ml_cell_set(varargout, numCols, 1)
            elif ml.ml_bool(ml.logical(ml.ml_sub(ml.round(dim), dim))):
                ml.error('CHEBFUN:CHEBFUN:size:dim', ml.ml_horzcat('Dimension argument must be a positive integer scalar', ' within indexing range.'))
            else:
                varargout = ml.ml_cell_set(varargout, 1, 1)
        else:
            varargout = ml.ml_cell_set(varargout, infDim, 1)
            varargout = ml.ml_cell_set(varargout, numCols, 2)
        return ml.ml_unpack_varargout(varargout, _nargout)
