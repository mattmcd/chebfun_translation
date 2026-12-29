"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/chebcoeffs2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebcoeffs2(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(f)):
            varargout = ml.ml_cell((ml.ml_empty(),))
            return ml.ml_unpack_varargout(varargout, _nargout)
        if ml.ml_bool(ml.ml_dispatch('iszero', f)):
            varargout = ml.ml_cell((0,))
            return ml.ml_unpack_varargout(varargout, _nargout)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
        cols = _out_0
        d = _out_1
        rows = _out_2
        cols_coeffs = ml.chebcoeffs(cols)
        rows_coeffs = ml.chebcoeffs(rows)
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell((ml.ml_mtimes(ml.ml_mtimes(cols_coeffs, d), ml.ml_transpose(rows_coeffs)),))
        elif ml.ml_bool(ml.ml_le(_nargout, 3)):
            varargout = ml.ml_cell((cols_coeffs, d, rows_coeffs))
        else:
            ml.error('CHEBFUN:SEPARABLEAPPROX:chebcoeffs2:outputs', 'Incorrect number of outputs.')
        return ml.ml_unpack_varargout(varargout, _nargout)
