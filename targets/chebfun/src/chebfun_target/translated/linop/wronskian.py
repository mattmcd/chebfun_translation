"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@linop/wronskian.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def wronskian(L: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (L,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    w = ml.ml_empty()
    W = ml.ml_empty()
    if ml.ml_bool(ml.ml_gt(ml.min(ml.size(ml.ml_getfield(L, 'blocks'))), 1)):
        ml.error('CHEBFUN:LINOP:wronskian:system', 'ODE systems not supported.')
    if ml.ml_bool(ml.ml_gt(_nargin, 2)):
        F = ml.ml_horzcat(*(varargin[0] if varargin else ()))
    else:
        F = ml.ml_cell_get(varargin, 1)
    c = ml.ml_dispatch('toCoeff', ml.ml_cell_get(ml.ml_getfield(L, 'blocks', False), 1))
    p = ml.ml_rdivide(ml.ml_cell_get(c, 2), ml.ml_cell_get(c, 1))
    dom = ml.ml_getfield(L, 'domain')
    a = ml.ml_get(dom, 1)
    n = ml.ml_sub(ml.size(c, 2), 1)
    nFuns = ml.size(F, 2)
    if ml.ml_bool(ml.ml_ne(nFuns, n)):
        ml.error('CHEBFUN:LINOP:wronskian:nFuns', 'Number of functions is not the same as the order of the operator.')
    W = ml.zeros(n)
    for i in ml.ml_iter(ml.ml_colon(1, n)):
        W = ml.ml_set_cow(W, ml.feval(F, a), i, ml.ML_COLON)
        F = ml.diff(F)
    A = ml.det(W)
    w = ml.ml_mtimes(A, ml.exp(ml.ml_neg(ml.cumsum(p))))
    w = ml.ml_add(ml.ml_sub(w, ml.ml_get(w, a)), A)
    return w
