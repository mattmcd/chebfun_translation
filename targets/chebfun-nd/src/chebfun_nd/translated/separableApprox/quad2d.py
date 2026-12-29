"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/quad2d.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def quad2d(f: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET, c: Any = _UNSET, d: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    I = ml.ml_empty()
    dom = ml.ml_getfield(f, 'domain')
    if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(a, ml.ml_get(dom, 1))) or ml.ml_bool(ml.ml_gt(b, ml.ml_get(dom, 2))))) or ml.ml_bool(ml.ml_lt(c, ml.ml_get(dom, 3))))) or ml.ml_bool(ml.ml_gt(d, ml.ml_get(dom, 4))))):
        ml.error('CHEBFUN:SEPARABLEAPPROX:quad2d:domain', "Can only integrate within the SEPARABLEAPPROX's domain")
    I = ml.integral2(ml.ml_dispatch('restrict', f, ml.ml_horzcat(a, b, c, d)))
    return I
