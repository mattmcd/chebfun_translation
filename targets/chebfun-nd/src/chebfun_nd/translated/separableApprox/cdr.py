"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/cdr.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cdr(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        d = ml.ml_empty()
        if ml.ml_bool(ml.isempty(f)):
            varargout = ml.cell(1, _nargout)
            return ml.ml_unpack_varargout(varargout, _nargout)
        cols = ml.ml_getfield(f, 'cols')
        rows = ml.ml_getfield(f, 'rows')
        piv = ml.ml_getfield(f, 'pivotValues')
        d = ml.ml_rdivide(1, piv)
        d = ml.ml_set_cow(d, 0, ml.ml_eq(ml.abs(d), ml.inf))
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell((d,))
        else:
            varargout = ml.ml_cell((cols, ml.diag(d), rows))
        return ml.ml_unpack_varargout(varargout, _nargout)
