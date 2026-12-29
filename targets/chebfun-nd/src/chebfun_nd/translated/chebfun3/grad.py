"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/grad.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def grad(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            out = ml.ml_dispatch('gradient', f)
            varargout = ml.ml_cell((out,))
        else:
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'gradient', f)
            fx = _out_0
            fy = _out_1
            fz = _out_2
            varargout = ml.ml_cell((fx, fy, fz))
        return ml.ml_unpack_varargout(varargout, _nargout)
