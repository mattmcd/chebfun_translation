"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/chebcoeffs3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebcoeffs3(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(f)):
            varargout = ml.ml_cell((ml.ml_empty(),))
            return ml.ml_unpack_varargout(varargout, _nargout)
        if ml.ml_bool(ml.ml_dispatch('iszero', f)):
            varargout = ml.ml_cell((0,))
            return ml.ml_unpack_varargout(varargout, _nargout)
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'tucker', f)
        core = _out_0
        cols = _out_1
        rows = _out_2
        tubes = _out_3
        cols_coeffs = ml.chebcoeffs(cols)
        rows_coeffs = ml.chebcoeffs(rows)
        tubes_coeffs = ml.chebcoeffs(tubes)
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell((chebfun3.txm(chebfun3.txm(chebfun3.txm(core, cols_coeffs, 1), rows_coeffs, 2), tubes_coeffs, 3),))
        elif ml.ml_bool(ml.ml_eq(_nargout, 4)):
            varargout = ml.ml_cell((core, cols_coeffs, rows_coeffs, tubes_coeffs))
        else:
            ml.error('CHEBFUN:CHEBFUN3:chebcoeffs3:outputs', 'Incorrect number of outputs.')
        return ml.ml_unpack_varargout(varargout, _nargout)
