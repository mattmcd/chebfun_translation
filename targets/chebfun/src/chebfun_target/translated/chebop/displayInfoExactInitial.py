"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/displayInfoExactInitial.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def displayInfoExactInitial(pref: Any = _UNSET) -> Any:
    display = ml.ml_getfield(pref, 'display')
    if ml.ml_bool(ml.strcmpi(display, 'iter')):
        dashString = ml.repmat('-', 1, 62)
        ml.fprintf('\\n%s\\n', dashString)
        ml.fprintf('Initial guess appears to be a solution of the BVP. \\n')
        ml.fprintf('Initial guess returned as the solution.\\n')
        ml.fprintf('%s\\n', dashString)
    return None
