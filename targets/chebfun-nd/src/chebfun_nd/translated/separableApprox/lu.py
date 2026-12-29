"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/lu.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def lu(f: Any = _UNSET, thresh: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, thresh) if _a is not _UNSET])
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            thresh = 0
        if ml.ml_bool(ml.isempty(f)):
            varargout = ml.cell(1, _nargin)
            return ml.ml_unpack_varargout(varargout, _nargout)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
        C = _out_0
        D = _out_1
        R = _out_2
        PivLoc = ml.ml_getfield(f, 'pivotLocations')
        PivSize = ml.ml_getfield(f, 'pivotValues')
        k = ml.length(f)
        Scl = ml.diag(ml.ml_get(C, ml.ml_get(PivLoc, ml.ML_COLON, 2), ml.ML_COLON))
        C = ml.ml_mtimes(C, ml.spdiags(ml.ml_rdivide(1, Scl), 0, k, k))
        R = ml.ml_mtimes(R, ml.ml_mtimes(ml.spdiags(Scl, 0, k, k), D))
        L = C
        U = R
        if ml.ml_bool(ml.ml_gt(thresh, 0)):
            newk = ml.find(ml.ml_lt(ml.abs(PivSize), thresh), 1, 'first')
            L = ml.ml_get(L, ml.ML_COLON, ml.ml_colon(1, newk))
            U = ml.ml_get(U, ml.ML_COLON, ml.ml_colon(1, newk))
        U = ml.ml_transpose(U)
        if ml.ml_bool(ml.ml_lt(_nargout, 2)):
            varargout = ml.ml_cell((L,))
        elif ml.ml_bool(ml.ml_eq(_nargout, 2)):
            varargout = ml.ml_cell((L, U))
        elif ml.ml_bool(ml.ml_eq(_nargout, 3)):
            varargout = ml.ml_cell((L, U, PivLoc))
        elif ml.ml_bool(ml.ml_eq(_nargout, 4)):
            varargout = ml.ml_cell((L, U, ml.ml_get(PivLoc, ml.ML_COLON, 1), ml.ml_get(PivLoc, ml.ML_COLON, 2)))
        return ml.ml_unpack_varargout(varargout, _nargout)
