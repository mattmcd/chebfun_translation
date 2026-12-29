"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/length.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def length(F: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        out1 = ml.ml_empty()
        out2 = ml.ml_empty()
        if ml.ml_bool(ml.isempty(F)):
            out1 = ml.ml_empty()
            out2 = ml.ml_empty()
            return ml.ml_return_n(_nargout, out1, out2)
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            out1 = ml.length(ml.ml_getfield(F, 'pivotValues'))
        else:
            out1 = ml.length(ml.ml_getfield(F, 'rows'))
            out2 = ml.length(ml.ml_getfield(F, 'cols'))
        return ml.ml_return_n(_nargout, out1, out2)
