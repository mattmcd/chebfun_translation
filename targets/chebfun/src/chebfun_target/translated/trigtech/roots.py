"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/roots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def roots(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    out = ml.ml_empty()
    r = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        out = ml.ml_empty()
        return out
    useMatlabsRootsCommand = ml.false
    pruneRoots = ml.false
    if ml.ml_bool(ml.ml_gt(_nargin, 1)):
        if ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 1), 'struct')):
            rootsPref = ml.ml_cell_get(varargin, 1)
            useMatlabsRootsCommand = ml.ml_getfield(rootsPref, 'all')
            pruneRoots = ml.ml_getfield(rootsPref, 'prune')
        else:
            j = 1
            while ml.ml_bool(ml.ml_le(j, ml.length(varargin))):
                if ml.ml_bool(ml.any(ml.strcmp(ml.lower(ml.ml_cell_get(varargin, j)), 'complex'))):
                    useMatlabsRootsCommand = ml.ml_cell_get(varargin, ml.ml_add(j, 1))
                    pruneRoots = ml.true
                    break
                elif ml.ml_bool(ml.any(ml.strcmp(ml.lower(ml.ml_cell_get(varargin, j)), 'all'))):
                    useMatlabsRootsCommand = ml.ml_cell_get(varargin, ml.ml_add(j, 1))
                    break
                j = ml.ml_add(j, 2)
    if ml.ml_bool(useMatlabsRootsCommand):
        numCols = ml.size(ml.ml_getfield(f, 'coeffs'), 2)
        r = ml.cell(1, numCols)
        for j in ml.ml_iter(ml.ml_colon(1, numCols)):
            fj = ml.ml_dispatch('simplify', ml.ml_dispatch('extractColumns', f, j))
            rTemp = ml.roots(ml.ml_get(ml.ml_getfield(fj, 'coeffs', False), ml.ml_colon(ml.ml_end(ml.ml_getfield(fj, 'coeffs', False), 0, 2), 1, ml.ml_neg(1)), ml.ML_COLON))
            rTemp = ml.ml_mtimes(ml.ml_mrdivide(ml.ml_neg(1j), ml.pi), ml.log(rTemp))
            if ml.ml_bool(pruneRoots):
                N = ml.ml_sub(ml.ceil(ml.ml_mrdivide(ml.length(ml.ml_getfield(fj, 'coeffs')), 2)), 1)
                a = ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mrdivide(1, N), ml.pi), ml.log(ml.ml_add(ml.ml_mrdivide(4, ml.ml_mtimes(10, ml.eps)), 1)))
                rTemp = ml.ml_get(rTemp, ml.ml_le(ml.abs(ml.imag(rTemp)), a))
            r = ml.ml_cell_set(r, rTemp, j)
        mlr = ml.max(ml.cellfun(ml.length, r))
        r = ml.cellfun((lambda mlr=mlr: (lambda x: ml.ml_vertcat(x, ml.ml_nan(ml.ml_sub(mlr, ml.length(x)), 1))))(), r, 'UniformOutput', ml.false)
        out = ml.cell2mat(r)
    else:
        g = chebtech1((lambda f=f: (lambda x: f.feval(x)))())
        out = ml.roots(g, *(varargin[0] if varargin else ()))
    return out
