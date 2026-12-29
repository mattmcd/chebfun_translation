"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/sphf2cartf.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sphf2cartf(f: Any = _UNSET, lam: Any = _UNSET, th: Any = _UNSET, coord: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, lam, th, coord) if _a is not _UNSET])
    g = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 3)):
        coord = 0
    if ml.ml_bool(ml.ml_eq(coord, 0)):
        x = ml.ml_times(ml.cos(lam), ml.sin(th))
        y = ml.ml_times(ml.sin(lam), ml.sin(th))
        z = ml.cos(th)
    elif ml.ml_bool(ml.ml_eq(coord, 1)):
        x = ml.ml_times(ml.cos(lam), ml.cos(th))
        y = ml.ml_times(ml.sin(lam), ml.cos(th))
        z = ml.sin(th)
    else:
        ml.error('SPHEREFUN:sphf2cartf:CoordSysUnknown', ml.ml_horzcat('Unknown coordinate ', 'system for the sphere.'))
    g = ml.feval(f, x, y, z)
    return g
