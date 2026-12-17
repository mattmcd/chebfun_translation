"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebmatrix/blockSizes.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def blockSizes(A: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell((ml.cellfun(ml.size, ml.ml_getfield(A, 'blocks'), 'uniform', ml.false),))
        else:
            varargout = ml.ml_cell_set(varargout, ml.cellfun((lambda x: ml.size(x, 1)), ml.ml_getfield(A, 'blocks')), 1)
            varargout = ml.ml_cell_set(varargout, ml.cellfun((lambda x: ml.size(x, 2)), ml.ml_getfield(A, 'blocks')), 2)
        return ml.ml_unpack_varargout(varargout, _nargout)
