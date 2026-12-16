"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech1/tensorGrid.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def tensorGrid(N: Any = _UNSET, dom: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    dim = ml.numel(N)
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        m = ml.ml_get(N, 1)
        out = chebtech1.chebpts(m, ml.ml_get(dom, ml.ml_colon(1, 2)), 1)
    elif ml.ml_bool(ml.ml_eq(dim, 2)):
        m = ml.ml_get(N, 1)
        n = ml.ml_get(N, 2)
        out = ml.cell(dim, 1)
        xx = chebtech1.chebpts(m, ml.ml_get(dom, ml.ml_colon(1, 2)), 1)
        yy = chebtech1.chebpts(n, ml.ml_get(dom, ml.ml_colon(3, 4)), 1)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ndgrid, xx, yy)
        xx = _out_0
        yy = _out_1
        out = ml.ml_cell_set(out, xx, 1)
        out = ml.ml_cell_set(out, yy, 2)
    else:
        m = ml.ml_get(N, 1)
        n = ml.ml_get(N, 2)
        p = ml.ml_get(N, 3)
        out = ml.cell(dim, 1)
        xx = chebtech1.chebpts(m, ml.ml_get(dom, ml.ml_colon(1, 2)), 1)
        yy = chebtech1.chebpts(n, ml.ml_get(dom, ml.ml_colon(3, 4)), 1)
        zz = chebtech1.chebpts(p, ml.ml_get(dom, ml.ml_colon(5, 6)), 1)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, xx, yy, zz)
        xx = _out_0
        yy = _out_1
        zz = _out_2
        out = ml.ml_cell_set(out, xx, 1)
        out = ml.ml_cell_set(out, yy, 2)
        out = ml.ml_cell_set(out, zz, 3)
    return out
