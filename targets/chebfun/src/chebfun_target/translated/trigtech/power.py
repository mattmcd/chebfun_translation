"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/power.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def power(f: Any = _UNSET, b: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    pref = f.techPref()
    if ml.ml_bool((ml.ml_bool(ml.isa(f, 'trigtech')) and ml.ml_bool(ml.isa(b, 'trigtech')))):
        g = ml.compose(f, ml.ml_power, b, pref)
    elif ml.ml_bool(ml.isa(f, 'trigtech')):
        g = ml.compose(f, (lambda b=b: (lambda f: ml.ml_power(f, b)))(), ml.ml_empty(), pref)
    else:
        g = ml.compose(b, (lambda f=f: (lambda b: ml.ml_power(f, b)))(), ml.ml_empty(), pref)
    return g
