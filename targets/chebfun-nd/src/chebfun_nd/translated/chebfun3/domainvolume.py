"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/domainvolume.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def domainvolume(f: Any = _UNSET) -> Any:
    vol = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        vol = 0
    else:
        dom = ml.ml_getfield(f, 'domain')
        vol = ml.ml_mtimes(ml.ml_mtimes(ml.diff(ml.ml_get(dom, ml.ml_colon(1, 2))), ml.diff(ml.ml_get(dom, ml.ml_colon(3, 4)))), ml.diff(ml.ml_get(dom, ml.ml_colon(5, 6))))
    return vol
