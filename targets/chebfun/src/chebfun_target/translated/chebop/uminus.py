"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/uminus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def uminus(A: Any = _UNSET) -> Any:
    if A is not _UNSET:
        A = ml.ml_copy(A)
    if ml.ml_bool(ml.isempty(ml.ml_getfield(A, 'op'))):
        return A
    else:
        funArgs = ml.ml_dispatch('getFunArgs', A)
        argStr = ml.ml_horzcat('@(', funArgs, ')')
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(A, 'opShow')))):
            op = ml.ml_getfield(A, 'opShow')
        else:
            op = ml.func2str(ml.ml_getfield(A, 'op'))
        A = ml.ml_setfield(A, 'opShow', ml.strrep(op, argStr, ml.ml_horzcat(argStr, '-')))
        A = ml.ml_setfield(A, 'op', ml.eval(ml.ml_horzcat('@(', funArgs, ') -A.op(', funArgs, ')')))
    return A
