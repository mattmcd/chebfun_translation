"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/vals2coeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vals2coeffs(U: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (U,) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            U = chebtech2.vals2coeffs(U)
            U = ml.ml_transpose(trigtech.vals2coeffs(ml.ml_transpose(U)))
            varargout = ml.ml_cell((U,))
        elif ml.ml_bool(ml.ml_eq(_nargin, 3)):
            S = ml.ml_cell_get(varargin, 1)
            V = ml.ml_cell_get(varargin, 2)
            U = chebtech2.vals2coeffs(U)
            V = trigtech.vals2coeffs(V)
            varargout = ml.ml_cell((U, S, V))
        else:
            ml.error('CHEBFUN:DISKFUN:vals2coeffs:inputs', 'The number of input arguments should be one or two.')
        return ml.ml_unpack_varargout(varargout, _nargout)
