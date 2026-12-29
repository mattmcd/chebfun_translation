"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/vscale.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vscale(f: Any = _UNSET) -> Any:
    vscl = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        vscl = 0
        return vscl
    techCol = ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f, 'cols'), 'funs', False), 1), 'tech')
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.length, f)
    m = _out_0
    n = _out_1
    p = _out_2
    m = ml.min(ml.max(m, 9), 41)
    n = ml.min(ml.max(n, 9), 41)
    p = ml.min(ml.max(p, 9), 41)
    dom = ml.ml_getfield(f, 'domain')
    x = mypoints(m, ml.ml_get(dom, ml.ml_colon(1, 2)), techCol)
    y = mypoints(n, ml.ml_get(dom, ml.ml_colon(3, 4)), techCol)
    z = mypoints(p, ml.ml_get(dom, ml.ml_colon(5, 6)), techCol)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, x, y, z)
    xx = _out_0
    yy = _out_1
    zz = _out_2
    vals = ml.feval(f, xx, yy, zz)
    vscl = ml.max(ml.abs(ml.ml_get(vals, ml.ML_COLON)))
    return vscl

def mypoints(n: Any = _UNSET, dom: Any = _UNSET, tech: Any = _UNSET) -> Any:
    x = ml.ml_empty()
    if ml.ml_bool(ml.isa(tech(), 'chebtech2')):
        x = chebpts(n, dom, 2)
    elif ml.ml_bool(ml.isa(tech(), 'chebtech1')):
        x = chebpts(n, dom, 1)
    elif ml.ml_bool(ml.isa(tech(), 'trigtech')):
        x = trigpts(n, dom)
    else:
        ml.error('CHEBFUN:CHEBFUN3:vscale:mypoints:techType', 'Unrecognized technology')
    return x
