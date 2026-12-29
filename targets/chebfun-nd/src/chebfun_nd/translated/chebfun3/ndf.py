"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/ndf.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def ndf(f: Any = _UNSET) -> Any:
    s = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        s = 0
    else:
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.rank, f)
        r1 = _out_0
        r2 = _out_1
        r3 = _out_2
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.length, f)
        m = _out_0
        n = _out_1
        p = _out_2
        s = ml.ml_add(ml.dot(ml.ml_horzcat(r1, r2, r3), ml.ml_horzcat(m, n, p)), ml.numel(ml.ml_getfield(f, 'core')))
    return s
