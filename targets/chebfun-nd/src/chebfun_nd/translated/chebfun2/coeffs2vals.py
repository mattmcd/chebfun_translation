"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/coeffs2vals.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def coeffs2vals(U: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (U,) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            U = chebtech2.coeffs2vals(U)
            U = ml.ml_transpose(chebtech2.coeffs2vals(ml.ml_transpose(U)))
            varargout = ml.ml_cell((U,))
        elif ml.ml_bool(ml.ml_eq(_nargin, 3)):
            S = ml.ml_cell_get(varargin, 1)
            V = ml.ml_cell_get(varargin, 2)
            U = chebtech2.coeffs2vals(U)
            V = chebtech2.coeffs2vals(V)
            varargout = ml.ml_cell_set(varargout, U, 1)
            varargout = ml.ml_cell_set(varargout, S, 2)
            varargout = ml.ml_cell_set(varargout, V, 3)
        else:
            ml.error('CHEBFUN:CHEBFUN2:coeffs2vals:inputs', 'The number of input arguments should be one or two.')
        return ml.ml_unpack_varargout(varargout, _nargout)
