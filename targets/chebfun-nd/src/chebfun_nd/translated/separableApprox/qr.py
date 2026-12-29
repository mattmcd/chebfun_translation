"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/qr.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def qr(f: Any = _UNSET, ignored: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(f)):
            varargout = ml.cell(1, _nargout)
            return ml.ml_unpack_varargout(varargout, _nargout)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
        C = _out_0
        D = _out_1
        R = _out_2
        sgns = ml.sign(ml.diag(D))
        C = ml.ml_mtimes(ml.ml_mtimes(C, ml.diag(sgns)), ml.sqrt(ml.abs(D)))
        R = ml.ml_mtimes(R, ml.sqrt(ml.abs(D)))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, C)
        Q = _out_0
        RC = _out_1
        R = ml.ml_mtimes(RC, ml.ml_transpose(R))
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell((Q,))
        elif ml.ml_bool(ml.ml_eq(_nargout, 2)):
            varargout = ml.ml_cell((Q, R))
        elif ml.ml_bool(ml.ml_eq(_nargout, 3)):
            E = ml.ml_getfield(f, 'pivotLocations')
            varargout = ml.ml_cell((Q, R, ml.ml_get(E, ml.ML_COLON, 1)))
        return ml.ml_unpack_varargout(varargout, _nargout)
