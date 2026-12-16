"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/dispData.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def dispData(f: Any = _UNSET) -> Any:
    data = ml.ml_empty()
    _nested_tmp = ml.ml_setfield(ml.ml_cell_get(data, 1), 'name', 'exponents')
    data = ml.ml_cell_set(data, _nested_tmp, 1)
    _nested_tmp = ml.ml_setfield(ml.ml_cell_get(data, 1), 'data', ml.ml_getfield(f, 'exponents'))
    data = ml.ml_cell_set(data, _nested_tmp, 1)
    return data
