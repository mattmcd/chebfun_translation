"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3v/size.m via matlab-backends (NumPy)."""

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
            varargout = ml.ml_cell((ml.ml_empty(), ml.ml_empty(), ml.ml_empty(), ml.ml_empty()))
            return ml.ml_unpack_varargout(varargout, _nargout)
        nF = ml.ml_getfield(F, 'nComponents')
        tr = ml.ml_getfield(F, 'isTransposed')
        if ml.ml_bool(ml.ml_not(tr)):
            K = nF
            M = ml.Inf
            N = ml.Inf
            P = ml.Inf
        else:
            P = nF
            K = ml.Inf
            M = ml.Inf
            N = ml.Inf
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
                varargout = ml.ml_cell((ml.ml_horzcat(K, M, N, P),))
            else:
                varargout = ml.ml_cell((K, M, N, P))
        else:
            ml.error('CHEBFUN:CHEBFUN3V:size:dim', 'Unrecognised dimension.')
        return ml.ml_unpack_varargout(varargout, _nargout)
