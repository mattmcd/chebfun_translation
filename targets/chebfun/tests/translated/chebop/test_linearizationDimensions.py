"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_linearizationDimensions.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_linearizationDimensions() -> Any:
    pass_ = ml.ml_empty()
    L = chebop((lambda x, u, v: ml.ml_add(u, v)))
    LL = linop(L)
    LLB = ml.ml_getfield(LL, 'blocks')
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isa(ml.ml_cell_get(LLB, 1), 'operatorBlock')) and ml.ml_bool(ml.isa(ml.ml_cell_get(LLB, 2), 'operatorBlock'))), 1)
    L = chebop((lambda x, u: ml.ml_add(ml.ml_cell_get(u, 1), ml.ml_cell_get(u, 2))))
    LL = linop(L)
    LLB = ml.ml_getfield(LL, 'blocks')
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isa(ml.ml_cell_get(LLB, 1), 'operatorBlock')) and ml.ml_bool(ml.isa(ml.ml_cell_get(LLB, 2), 'operatorBlock'))), 2)
    L = chebop((lambda x, u, v: ml.ml_add(ml.diff(u), v)))
    LL = linop(L)
    LLB = ml.ml_getfield(LL, 'blocks')
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isa(ml.ml_cell_get(LLB, 1), 'operatorBlock')) and ml.ml_bool(ml.isa(ml.ml_cell_get(LLB, 2), 'chebfun'))), 3)
    L = chebop((lambda x, u, v: ml.ml_add(u, ml.diff(v))))
    LL = linop(L)
    LLB = ml.ml_getfield(LL, 'blocks')
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isa(ml.ml_cell_get(LLB, 1), 'chebfun')) and ml.ml_bool(ml.isa(ml.ml_cell_get(LLB, 2), 'operatorBlock'))), 4)
    L = chebop((lambda x, u, v: ml.ml_add(ml.diff(u), ml.diff(v))))
    LL = linop(L)
    LLB = ml.ml_getfield(LL, 'blocks')
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isa(ml.ml_cell_get(LLB, 1), 'operatorBlock')) and ml.ml_bool(ml.isa(ml.ml_cell_get(LLB, 2), 'operatorBlock'))), 5)
    L = chebop((lambda x, u, v: ml.ml_vertcat(ml.ml_add(u, ml.diff(v)), ml.ml_add(ml.diff(u), v))))
    LL = linop(L)
    LLB = ml.ml_getfield(LL, 'blocks')
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(ml.ml_cell_get(LLB, 1, 1), 'operatorBlock')) and ml.ml_bool(ml.isa(ml.ml_cell_get(LLB, 2, 1), 'operatorBlock')))) and ml.ml_bool(ml.isa(ml.ml_cell_get(LLB, 1, 2), 'operatorBlock')))) and ml.ml_bool(ml.isa(ml.ml_cell_get(LLB, 2, 2), 'operatorBlock'))), 6)
    L = chebop((lambda x, u, v, w: ml.ml_add(ml.ml_add(u, ml.diff(v)), w)))
    LL = linop(L)
    LLB = ml.ml_getfield(LL, 'blocks')
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isa(ml.ml_cell_get(LLB, 1), 'chebfun')) and ml.ml_bool(ml.isa(ml.ml_cell_get(LLB, 2), 'operatorBlock')))) and ml.ml_bool(ml.isa(ml.ml_cell_get(LLB, 3), 'chebfun'))), 7)
    L = chebop((lambda x, u, v, w: ml.ml_vertcat(ml.ml_add(ml.ml_add(u, ml.diff(v)), w), ml.ml_add(ml.ml_add(u, v), ml.diff(w)))))
    LL = linop(L)
    LLB = ml.ml_getfield(LL, 'blocks')
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(ml.ml_cell_get(LLB, 1, 1), 'chebfun')) and ml.ml_bool(ml.isa(ml.ml_cell_get(LLB, 2, 1), 'chebfun')))) and ml.ml_bool(ml.isa(ml.ml_cell_get(LLB, 1, 2), 'operatorBlock')))) and ml.ml_bool(ml.isa(ml.ml_cell_get(LLB, 2, 2), 'operatorBlock')))) and ml.ml_bool(ml.isa(ml.ml_cell_get(LLB, 1, 3), 'operatorBlock')))) and ml.ml_bool(ml.isa(ml.ml_cell_get(LLB, 2, 3), 'operatorBlock'))), 8)
    return pass_
