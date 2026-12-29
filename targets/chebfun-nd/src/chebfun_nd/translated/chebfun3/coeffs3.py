"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/coeffs3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def coeffs3(f: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, p: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, m, n, p) if _a is not _UNSET])
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(f)):
            varargout = ml.ml_cell((ml.ml_empty(),))
            return ml.ml_unpack_varargout(varargout, _nargout)
        if ml.ml_bool(ml.ml_dispatch('iszero', f)):
            if ml.ml_bool(ml.ml_eq(_nargin, 1)):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.length, f)
                m = _out_0
                n = _out_1
                p = _out_2
            elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
                n = m
                p = m
            varargout = ml.ml_cell((ml.zeros(m, n, p),))
            return ml.ml_unpack_varargout(varargout, _nargout)
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'chebcoeffs3', f)
        core = _out_0
        cols_coeffs = _out_1
        rows_coeffs = _out_2
        tubes_coeffs = _out_3
        if ml.ml_bool(ml.ml_eq(_nargin, 2)):
            n = m
            p = m
        if ml.ml_bool(ml.ml_gt(_nargin, 1)):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, cols_coeffs)
            mf = _out_0
            m2f = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, rows_coeffs)
            nf = _out_0
            n2f = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, tubes_coeffs)
            pf = _out_0
            p2f = _out_1
            if ml.ml_bool(ml.ml_lt(mf, m)):
                cols_coeffs = ml.ml_vertcat(cols_coeffs, ml.zeros(ml.ml_sub(m, mf), m2f))
            else:
                cols_coeffs = ml.ml_get(cols_coeffs, ml.ml_colon(1, m), ml.ML_COLON)
            if ml.ml_bool(ml.ml_lt(nf, n)):
                rows_coeffs = ml.ml_vertcat(rows_coeffs, ml.zeros(ml.ml_sub(n, nf), n2f))
            else:
                rows_coeffs = ml.ml_get(rows_coeffs, ml.ml_colon(1, n), ml.ML_COLON)
            if ml.ml_bool(ml.ml_lt(pf, p)):
                tubes_coeffs = ml.ml_vertcat(tubes_coeffs, ml.zeros(ml.ml_sub(p, pf), p2f))
            else:
                tubes_coeffs = ml.ml_get(tubes_coeffs, ml.ml_colon(1, p), ml.ML_COLON)
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell((chebfun3.txm(chebfun3.txm(chebfun3.txm(core, cols_coeffs, 1), rows_coeffs, 2), tubes_coeffs, 3),))
        elif ml.ml_bool(ml.ml_le(_nargout, 4)):
            varargout = ml.ml_cell((core, cols_coeffs, rows_coeffs, tubes_coeffs))
        else:
            ml.error('CHEBFUN:CHEBFUN3:coeffs3:outputs', 'Incorrect number of outputs.')
        return ml.ml_unpack_varargout(varargout, _nargout)
