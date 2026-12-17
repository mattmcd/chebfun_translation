"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ultraS/toFunctionIn.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def toFunctionIn(disc: Any = _UNSET, coeffs: Any = _UNSET) -> Any:
    f = ml.ml_empty()
    funs = ml.ml_empty()
    dom = ml.ml_getfield(disc, 'domain')
    c = ml.mat2cell(ml.full(coeffs), ml.ml_getfield(disc, 'dimension'))
    funs = ml.cell(ml.numel(c), 1)
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(c))):
        ct = chebtech2(ml.ml_cell((ml.ml_empty(), ml.ml_cell_get(c, k))))
        funs = ml.ml_cell_set(funs, bndfun(ct, ml.struct('domain', ml.ml_get(dom, ml.ml_colon(k, ml.ml_add(k, 1))))), k)
    f = chebfun(funs)
    return f
