"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/size.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def size(F: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (F,) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        S = ml.ml_empty()
        if ml.ml_bool(ml.isempty(F)):
            S = ml.ml_empty()
        else:
            S = ml.size(ml.ml_getfield(F, 'coeffs'))
            if ml.ml_bool(ml.ml_eq(ml.numel(S), 2)):
                S = ml.ml_set_cow(S, 1, 3)
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            if ml.ml_bool(ml.ml_gt(_nargin, 1)):
                S = ml.ml_get(S, ml.ml_cell_get(varargin, 1))
            varargout = ml.ml_cell((S,))
        else:
            varargout = ml.ml_cell((ml.ml_get(S, 1), ml.ml_get(S, 2), ml.ml_get(S, 3)))
        return ml.ml_unpack_varargout(varargout, _nargout)
