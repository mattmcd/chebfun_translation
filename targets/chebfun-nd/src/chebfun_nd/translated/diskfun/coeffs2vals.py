"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/coeffs2vals.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def coeffs2vals(U: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (U,) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, U)
            m = _out_0
            n = _out_1
            U = chebtech2.coeffs2vals(U)
            U = ml.ml_transpose(trigtech.coeffs2vals(ml.ml_transpose(U)))
            U = ml.real(U)
            varargout = ml.ml_cell((U,))
        elif ml.ml_bool(ml.ml_eq(_nargin, 3)):
            S = ml.ml_cell_get(varargin, 1)
            V = ml.ml_cell_get(varargin, 2)
            U = chebtech2.coeffs2vals(U)
            V = trigtech.coeffs2vals(V)
            varargout = ml.ml_cell((U, S, V))
        else:
            ml.error('CHEBFUN:DISKFUN:coeffs2vals:inputs', 'The number of input arguments should be one or three.')
        return ml.ml_unpack_varargout(varargout, _nargout)
