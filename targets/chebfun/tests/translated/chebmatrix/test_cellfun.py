"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebmatrix/test_cellfun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_cellfun(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    corr = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(666)
    R1 = ml.rand(5, 4)
    A = chebmatrix(R1)
    nA = ml.cellfun(ml.norm, A)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isa(nA, 'chebmatrix')) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(nA), ml.size(A)))))) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.cell2mat(ml.ml_getfield(A, 'blocks')), ml.abs(R1))), 0))), 1)
    nA = ml.cellfun(ml.norm, A, 'UniformOutput', ml.true)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isnumeric(nA)) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(nA), ml.size(A)))))) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(nA, ml.abs(R1))), 0))), 2)
    R2 = ml.rand(5, 4)
    B = chebmatrix(R2)
    AB = ml.cellfun(ml.ml_times, A, B)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isa(AB, 'chebmatrix')) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(AB), ml.size(A)))))) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.cell2mat(ml.ml_getfield(AB, 'blocks')), ml.ml_times(R1, R2))), 0))), 3)
    A = chebmatrix(chebfun(R1))
    B = chebmatrix(chebfun(R2))
    I = ml.cellfun((lambda x, y: ml.sqrt(ml.sum(ml.ml_times(x, y)))), A, B, 'UniformOutput', ml.true)
    corr = ml.zeros(1, 4)
    for colCounter in ml.ml_iter(ml.ml_colon(1, ml.size(A, 2))):
        corr = ml.ml_set(corr, ml.sqrt(ml.sum(ml.ml_times(ml.ml_cell_get(A, colCounter), ml.ml_cell_get(B, colCounter)))), colCounter)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isnumeric(I)) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(I), ml.size(A)))))) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(I, corr)), 0))), 4)
    return pass_
