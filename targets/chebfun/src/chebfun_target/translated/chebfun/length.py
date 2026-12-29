"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/length.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def length(F: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        out = ml.ml_empty()
        lengthFuns = ml.ml_empty()
        if ml.ml_bool(ml.isempty(F)):
            out = 0
        else:
            out = ml.zeros(1, ml.numel(F))
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
                out = ml.ml_set_cow(out, ml.sum(ml.cellfun(ml.length, ml.ml_getfield(ml.ml_get(F, k), 'funs'))), k)
            out = ml.max(out)
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargout, 1)) and ml.ml_bool(ml.ml_eq(ml.ml_dispatch('numColumns', F), 1)))):
            lengthFuns = ml.ml_transpose(ml.cellfun(ml.length, ml.ml_getfield(ml.ml_get(F, 1), 'funs')))
            if ml.ml_bool(ml.ml_getfield(ml.ml_get(F, 1), 'isTransposed')):
                lengthFuns = ml.ml_transpose(lengthFuns)
        else:
            lengthFuns = ml.NaN
        return ml.ml_return_n(_nargout, out, lengthFuns)
