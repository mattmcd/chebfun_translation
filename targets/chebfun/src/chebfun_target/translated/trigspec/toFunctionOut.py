"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigspec/toFunctionOut.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def toFunctionOut(disc: Any = _UNSET, coeffs: Any = _UNSET, cutoff: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (disc, coeffs, cutoff) if _a is not _UNSET])
    if cutoff is not _UNSET:
        cutoff = ml.ml_copy(cutoff)
    f = ml.ml_empty()
    fun = ml.ml_empty()
    m = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 3)):
        if ml.ml_bool(ml.ml_not(ml.mod(cutoff, 2))):
            m = ml.ml_add(cutoff, 1)
        else:
            m = cutoff
    else:
        m = ml.inf
    if ml.ml_bool(ml.ml_ne(ml.length(m), ml.numel(coeffs))):
        m = ml.ml_mtimes(ml.max(m), ml.ones(ml.numel(coeffs), 1))
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(coeffs))):
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, coeffs)
        N = _out_0
        if ml.ml_bool(ml.ml_not(ml.mod(N, 2))):
            coeffs = ml.ml_vertcat(ml.ml_mtimes(0.5, ml.ml_get(coeffs, 1, ml.ML_COLON)), ml.ml_get(coeffs, ml.ml_colon(2, ml.ml_end(coeffs, 0, 2)), ml.ML_COLON), ml.ml_mtimes(0.5, ml.ml_get(coeffs, ml.ml_colon(1, ml.ml_end(coeffs, 0, 2)), ml.ML_COLON)))
            N = ml.ml_add(N, 1)
        C = ml.ceil(ml.ml_mrdivide(N, 2))
        m = ml.ml_set_cow(m, ml.min(N, ml.ml_get(m, k)), k)
        c = ml.ceil(ml.ml_mrdivide(ml.ml_get(m, k), 2))
        inds = ml.ml_colon(1, ml.ml_get(m, k))
        inds = ml.ml_add(inds, ml.ml_sub(C, c))
        coeffs = ml.ml_get(coeffs, inds, ml.ML_COLON)
    dom = ml.ml_getfield(disc, 'domain')
    tech = trigtech(ml.ml_cell((ml.ml_empty(), coeffs)))
    fun = ml.ml_cell_set(fun, bndfun(tech, ml.struct('domain', dom)), 1)
    f = chebfun(fun)
    return f
