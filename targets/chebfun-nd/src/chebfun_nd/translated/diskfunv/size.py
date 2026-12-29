"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfunv/size.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def size(F: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (F, dim) if _a is not _UNSET])
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(F)):
            varargout = ml.ml_cell((ml.ml_empty(), ml.ml_empty()))
            return ml.ml_unpack_varargout(varargout, _nargout)
        nF = ml.ml_getfield(F, 'nComponents')
        trans = ml.ml_getfield(F, 'isTransposed')
        if ml.ml_bool(ml.ml_not(trans)):
            K = nF
            M = ml.inf
            N = ml.inf
        else:
            N = nF
            K = ml.inf
            M = ml.inf
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            dim = 0
        if ml.ml_bool(ml.ml_eq(dim, 1)):
            varargout = ml.ml_cell((K,))
        elif ml.ml_bool(ml.ml_eq(dim, 2)):
            varargout = ml.ml_cell((M,))
        elif ml.ml_bool(ml.ml_eq(dim, 3)):
            varargout = ml.ml_cell((N,))
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(dim, 0)) and ml.ml_bool(ml.ml_eq(_nargin, 1)))):
            if ml.ml_bool(ml.ml_le(_nargout, 1)):
                varargout = ml.ml_cell((ml.ml_horzcat(K, M, N),))
            else:
                varargout = ml.ml_cell((K, M, N))
        else:
            ml.error('CHEBFUN:DISKFUNV:size:dim', 'Unrecognised dimension.')
        return ml.ml_unpack_varargout(varargout, _nargout)
