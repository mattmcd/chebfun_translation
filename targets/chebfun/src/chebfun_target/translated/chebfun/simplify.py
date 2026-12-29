"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/simplify.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def simplify(F: Any = _UNSET, tol: Any = _UNSET, useGlobalTol: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (F, tol, useGlobalTol) if _a is not _UNSET])
    if F is not _UNSET:
        F = ml.ml_copy(F)
    vscaleGlobal = ml.ml_empty()
    isTrans = ml.ml_getfield(F, 'isTransposed')
    if ml.ml_bool(isTrans):
        F = ml.ml_transpose(F)
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 1)) or ml.ml_bool(ml.isempty(tol)))):
        tol = ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'techPrefs'), 'chebfuneps')
    elif ml.ml_bool(ml.isa(tol, 'chebfunpref')):
        tol = ml.ml_getfield(ml.ml_getfield(tol, 'techPrefs'), 'chebfuneps')
    if ml.ml_bool((ml.ml_bool(ml.ml_le(_nargin, 2)) or ml.ml_bool(ml.isempty(useGlobalTol)))):
        useGlobalTol = ml.false
    else:
        useGlobalTol = ml.strcmp(useGlobalTol, 'globaltol')
    if ml.ml_bool(ml.ml_eq(ml.numel(F), 1)):
        vscaleLocal = ml.get(F, 'vscale-local', 2)
        vscaleGlobal = ml.max(vscaleLocal, ml.ml_empty(), 1)
        if ml.ml_bool(useGlobalTol):
            vscaleGlobal = ml.ml_set_cow(vscaleGlobal, ml.max(vscaleGlobal, ml.ml_empty(), 2), ml.ML_COLON)
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(F, 'funs')))):
            tolk = ml.ml_rdivide(ml.ml_mtimes(tol, vscaleGlobal), ml.ml_get(vscaleLocal, k, ml.ML_COLON))
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'funs'), ml.ml_dispatch('simplify', ml.ml_cell_get(ml.ml_getfield(F, 'funs', False), k), tolk), k)
            F = ml.ml_setfield(F, 'funs', _nested_tmp)
    else:
        vscaleLocal = ml.get(F, 'vscale-local', 0)
        m = ml.numel(vscaleLocal)
        if ml.ml_bool(useGlobalTol):
            vscaleGlobal = ml.ml_mtimes(ml.ml_dispatch('vscale', F), ml.ones(1, m))
        else:
            vscaleGlobal = ml.zeros(1, m)
            for j in ml.ml_iter(ml.ml_colon(1, m)):
                vscaleGlobal = ml.ml_set_cow(vscaleGlobal, ml.max(ml.cell2mat(ml.ml_cell_get(vscaleLocal, j))), j)
        for j in ml.ml_iter(ml.ml_colon(1, m)):
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(ml.ml_get(F, j), 'funs')))):
                toljk = ml.ml_rdivide(ml.ml_mtimes(tol, ml.ml_get(vscaleGlobal, j)), ml.ml_cell_get(ml.ml_cell_get(vscaleLocal, j), k))
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(ml.ml_get(F, j), 'funs'), ml.ml_dispatch('simplify', ml.ml_cell_get(ml.ml_getfield(ml.ml_get(F, j), 'funs', False), k), toljk), k)
                _nested_tmp = ml.ml_setfield(ml.ml_get(F, j), 'funs', _nested_tmp)
                F = ml.ml_set_cow(F, _nested_tmp, j)
    if ml.ml_bool(isTrans):
        F = ml.ml_transpose(F)
    return F
