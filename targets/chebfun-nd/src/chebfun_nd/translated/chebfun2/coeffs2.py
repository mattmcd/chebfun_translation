"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/coeffs2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def coeffs2(f: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, m, n) if _a is not _UNSET])
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(f)):
            if ml.ml_bool(ml.ml_le(_nargout, 1)):
                varargout = ml.ml_cell((ml.ml_empty(),))
            elif ml.ml_bool(ml.ml_eq(_nargout, 3)):
                varargout = ml.ml_cell((ml.ml_empty(), ml.ml_empty(), ml.ml_empty()))
            else:
                ml.error('CHEBFUN:CHEBFUN2:coeffs2:outputs', 'Incorrect number of outputs.')
            return ml.ml_unpack_varargout(varargout, _nargout)
        if ml.ml_bool(ml.ml_dispatch('iszero', f)):
            if ml.ml_bool(ml.ml_eq(_nargin, 2)):
                n = m
            elif ml.ml_bool(ml.ml_eq(_nargin, 1)):
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
                n = _out_0
                m = _out_1
            if ml.ml_bool(ml.ml_le(_nargout, 1)):
                varargout = ml.ml_cell((ml.zeros(m, n),))
            elif ml.ml_bool(ml.ml_eq(_nargout, 3)):
                varargout = ml.ml_cell((ml.zeros(m, 1), ml.diag(1), ml.zeros(n, 1)))
            else:
                ml.error('CHEBFUN:CHEBFUN2:coeffs2:outputs', 'Incorrect number of outputs.')
            return ml.ml_unpack_varargout(varargout, _nargout)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'chebcoeffs2', f)
        cols_coeffs = _out_0
        d = _out_1
        rows_coeffs = _out_2
        if ml.ml_bool(ml.ml_eq(_nargin, 2)):
            n = m
        if ml.ml_bool(ml.ml_gt(_nargin, 1)):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, cols_coeffs)
            mf = _out_0
            ignored = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, rows_coeffs)
            nf = _out_0
            rf = _out_1
            if ml.ml_bool(ml.ml_le(mf, m)):
                cols_coeffs = ml.ml_vertcat(cols_coeffs, ml.zeros(ml.ml_sub(m, mf), rf))
            else:
                cols_coeffs = ml.ml_get(cols_coeffs, ml.ml_colon(1, m), ml.ML_COLON)
            if ml.ml_bool(ml.ml_le(nf, n)):
                rows_coeffs = ml.ml_vertcat(rows_coeffs, ml.zeros(ml.ml_sub(n, nf), rf))
            else:
                rows_coeffs = ml.ml_get(rows_coeffs, ml.ml_colon(1, n), ml.ML_COLON)
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell((ml.ml_mtimes(ml.ml_mtimes(cols_coeffs, d), ml.ml_transpose(rows_coeffs)),))
        elif ml.ml_bool(ml.ml_eq(_nargout, 3)):
            varargout = ml.ml_cell((cols_coeffs, d, rows_coeffs))
        else:
            ml.error('CHEBFUN:CHEBFUN2:coeffs2:outputs', 'Incorrect number of outputs.')
        return ml.ml_unpack_varargout(varargout, _nargout)
