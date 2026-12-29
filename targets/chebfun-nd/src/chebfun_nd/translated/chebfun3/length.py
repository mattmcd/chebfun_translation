"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/length.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def length(F: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(F)):
            if ml.ml_bool(ml.ml_le(_nargout, 1)):
                varargout = ml.ml_cell((ml.ml_empty(),))
            else:
                varargout = ml.ml_cell((ml.ml_empty(), ml.ml_empty(), ml.ml_empty()))
            return ml.ml_unpack_varargout(varargout, _nargout)
        if ml.ml_bool(ml.ml_dispatch('iszero', F)):
            if ml.ml_bool(ml.ml_le(_nargout, 1)):
                varargout = ml.ml_cell((1,))
            else:
                varargout = ml.ml_cell((1, 1, 1))
            return ml.ml_unpack_varargout(varargout, _nargout)
        m = ml.length(ml.ml_getfield(F, 'cols'))
        n = ml.length(ml.ml_getfield(F, 'rows'))
        p = ml.length(ml.ml_getfield(F, 'tubes'))
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell((ml.max(ml.ml_horzcat(m, n, p)),))
        else:
            varargout = ml.ml_cell((m, n, p))
        return ml.ml_unpack_varargout(varargout, _nargout)
