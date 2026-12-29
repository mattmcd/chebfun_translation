"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/poldec.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def poldec(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        U = ml.ml_empty()
        H = ml.ml_empty()
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, f)
        u = _out_0
        S = _out_1
        v = _out_2
        U = ml.ml_mtimes(u, ml.ml_ctranspose(v))
        H = ml.ml_mtimes(ml.ml_mtimes(v, S), ml.ml_ctranspose(v))
        if ml.ml_bool(ml.ml_gt(_nargout, 1)):
            varargout = ml.ml_cell((U, H))
        else:
            varargout = ml.ml_cell((U,))
        return ml.ml_return_n(_nargout, U, H)
