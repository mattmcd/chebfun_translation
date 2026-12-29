"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/sph2cart.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sph2cart(th: Any = _UNSET, phi: Any = _UNSET, r: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        y = ml.ml_empty()
        z = ml.ml_empty()
        z = ml.ml_times(r, ml.sin(phi))
        rcos = ml.ml_times(r, ml.cos(phi))
        x = ml.ml_times(rcos, ml.cos(th))
        y = ml.ml_times(rcos, ml.sin(th))
        return ml.ml_return_n(_nargout, x, y, z)
