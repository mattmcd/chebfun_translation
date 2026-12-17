"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebmatrix/changeTech.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def changeTech(A: Any = _UNSET, newtech: Any = _UNSET) -> Any:
    if A is not _UNSET:
        A = ml.ml_copy(A)
    if ml.ml_bool(ml.isempty(A)):
        return A
    s = ml.cellfun((lambda b: ml.min(ml.size(b))), ml.ml_getfield(A, 'blocks'))
    if ml.ml_bool(ml.ml_not(ml.all(ml.isfinite(ml.ml_get(s, ml.ML_COLON))))):
        ml.error('CHEBFUN:CHEBMATRIX:changeTech:notSupported', ml.ml_horzcat('CHANGETECH of a CHEBMATRIX with inf x inf block(s)', ' is not supported.'))
    A = ml.ml_setfield(A, 'blocks', ml.cellfun((lambda newtech=newtech: (lambda v: changeFunction(v, newtech)))(), ml.ml_getfield(A, 'blocks'), 'uniformOutput', ml.false))
    return A

def changeFunction(f: Any = _UNSET, newTech: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.isa(f, 'chebfun')):
        f = ml.ml_dispatch('changeTech', f, newTech)
    return f
