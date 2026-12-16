"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/parseDataInputs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def parseDataInputs(data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    if data is not _UNSET:
        data = ml.ml_copy(data)
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isfield(data, 'vscale'))) or ml.ml_bool(ml.isempty(ml.ml_getfield(data, 'vscale'))))):
        data = ml.ml_setfield(data, 'vscale', 0)
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isfield(data, 'hscale'))) or ml.ml_bool(ml.isempty(ml.ml_getfield(data, 'hscale'))))):
        data = ml.ml_setfield(data, 'hscale', 1)
    return data
