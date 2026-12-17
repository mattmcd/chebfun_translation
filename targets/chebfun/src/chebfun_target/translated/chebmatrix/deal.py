"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebmatrix/deal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def deal(X: Any = _UNSET, simplifyFlag: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (X, simplifyFlag) if _a is not _UNSET])
        varargout = ml.ml_cell()
        blocks = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            simplifyFlag = ml.true
        if ml.ml_bool(ml.ml_gt(_nargout, ml.prod(ml.size(X)))):
            ml.error('CHEBFUN:CHEBMATRIX:deal:tooManyOutputs', ml.ml_horzcat('Number of outputs should be less than or equal ', 'to the number of elements in input chebmatrix.'))
        X = ml.ml_transpose(X)
        blocks = ml.ml_get(ml.ml_getfield(X, 'blocks', False), ml.ML_COLON)
        if ml.ml_bool(simplifyFlag):
            for blockCounter in ml.ml_iter(ml.ml_colon(1, ml.length(blocks))):
                if ml.ml_bool(ml.isa(ml.ml_cell_get(blocks, blockCounter), 'chebfun')):
                    blocks = ml.ml_cell_set(blocks, ml.ml_dispatch('simplify', ml.ml_cell_get(blocks, blockCounter)), blockCounter)
        varargout = ml.ml_get(blocks, ml.ml_colon(1, _nargout))
        return ml.ml_unpack_varargout(varargout, _nargout)
