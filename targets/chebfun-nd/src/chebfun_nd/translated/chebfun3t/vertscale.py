"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3t/vertscale.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vertscale(f: Any = _UNSET) -> Any:
    vscl = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        vscl = 0
        return vscl
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.length, f)
    m = _out_0
    n = _out_1
    p = _out_2
    m = ml.min(ml.max(m, 9), 41)
    n = ml.min(ml.max(n, 9), 41)
    p = ml.min(ml.max(p, 9), 41)
    dom = ml.ml_getfield(f, 'domain')
    x = chebpts(m, ml.ml_get(dom, ml.ml_colon(1, 2)))
    y = chebpts(n, ml.ml_get(dom, ml.ml_colon(3, 4)))
    z = chebpts(p, ml.ml_get(dom, ml.ml_colon(5, 6)))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, x, y, z)
    xx = _out_0
    yy = _out_1
    zz = _out_2
    vals = ml.feval(f, xx, yy, zz)
    vscl = ml.max(ml.abs(ml.ml_get(vals, ml.ML_COLON)))
    return vscl
