"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3t/length.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def length(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(f)):
            if ml.ml_bool(ml.ml_le(_nargout, 1)):
                varargout = ml.ml_cell((ml.ml_empty(),))
            else:
                varargout = ml.ml_cell((ml.ml_empty(), ml.ml_empty(), ml.ml_empty()))
            return ml.ml_unpack_varargout(varargout, _nargout)
        coeffs = ml.ml_getfield(f, 'coeffs')
        if ml.ml_bool(ml.ml_lt(ml.ndims(coeffs), 3)):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, coeffs)
            m = _out_0
            n = _out_1
            p = 1
        else:
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, coeffs)
            m = _out_0
            n = _out_1
            p = _out_2
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell((ml.max(ml.ml_horzcat(m, n, p)),))
        else:
            varargout = ml.ml_cell((m, n, p))
        return ml.ml_unpack_varargout(varargout, _nargout)
