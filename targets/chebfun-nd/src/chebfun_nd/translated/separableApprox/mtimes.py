"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/mtimes.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mtimes(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if g is not _UNSET:
        g = ml.ml_copy(g)
    h = ml.ml_empty()
    if ml.ml_bool(ml.isa(f, 'separableApprox')):
        if ml.ml_bool(ml.isa(g, 'double')):
            if ml.ml_bool(ml.ml_eq(ml.numel(g), 1)):
                h = f
                if ml.ml_bool(ml.ml_ne(g, 0)):
                    h = ml.ml_setfield(h, 'pivotValues', ml.ml_rdivide(ml.ml_getfield(h, 'pivotValues'), g))
                else:
                    h = ml.ml_setfield(h, 'cols', ml.ml_mtimes(0, ml.ml_get(ml.ml_getfield(h, 'cols', False), ml.ML_COLON, 1)))
                    h = ml.ml_setfield(h, 'rows', ml.ml_mtimes(0, ml.ml_get(ml.ml_getfield(h, 'rows', False), ml.ML_COLON, 1)))
                    h = ml.ml_setfield(h, 'pivotValues', ml.inf)
                    if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(h, 'pivotLocations')))):
                        h = ml.ml_setfield(h, 'pivotLocations', ml.ml_get(ml.ml_getfield(h, 'pivotLocations', False), 1, ml.ML_COLON))
            else:
                ml.error('CHEBFUN:SEPARABLEAPPROX:mtimes:size', 'Sizes are inconsistent.')
        elif ml.ml_bool(ml.isa(g, 'chebfun')):
            cols = ml.ml_getfield(f, 'cols')
            rows = ml.ml_getfield(f, 'rows')
            fScl = ml.diag(ml.ml_rdivide(1, ml.ml_getfield(f, 'pivotValues')))
            X = ml.ml_dispatch('innerProduct', rows, g)
            h = ml.ml_mtimes(ml.ml_mtimes(cols, fScl), X)
        elif ml.ml_bool(ml.isa(g, 'separableApprox')):
            if ml.ml_bool(ml.ml_not(ml.strcmp(ml.class_(f), ml.class_(g)))):
                ml.error('CHEBFUN:SEPARABLEAPPROX:plus:unknown', ml.ml_horzcat("Undefined function 'mtimes' for input arguments of type %s ", 'and %s. Try converting to the same type.'), ml.class_(f), ml.class_(g))
            fCols = ml.ml_getfield(f, 'cols')
            fRows = ml.ml_getfield(f, 'rows')
            f_PivotSigns = ml.diag(ml.sign(ml.ml_getfield(f, 'pivotValues')))
            fScl = ml.diag(ml.sqrt(ml.ml_rdivide(1, ml.abs(ml.ml_getfield(f, 'pivotValues')))))
            fCols = ml.ml_mtimes(ml.ml_mtimes(fCols, fScl), f_PivotSigns)
            fRows = ml.ml_mtimes(fRows, fScl)
            gCols = ml.ml_getfield(g, 'cols')
            gRows = ml.ml_getfield(g, 'rows')
            g_PivotSigns = ml.diag(ml.sign(ml.ml_getfield(g, 'pivotValues')))
            gScl = ml.diag(ml.sqrt(ml.ml_rdivide(1, ml.abs(ml.ml_getfield(g, 'pivotValues')))))
            gCols = ml.ml_mtimes(gCols, gScl)
            gRows = ml.ml_mtimes(ml.ml_mtimes(gRows, gScl), g_PivotSigns)
            X = ml.ml_dispatch('innerProduct', fRows, gCols)
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, X, 'econ')
            U = _out_0
            S = _out_1
            V = _out_2
            h = f
            h = ml.ml_setfield(h, 'cols', ml.ml_mtimes(fCols, U))
            h = ml.ml_setfield(h, 'rows', ml.ml_mtimes(gRows, V))
            h = ml.ml_setfield(h, 'pivotValues', ml.ml_rdivide(1, ml.diag(S)))
        elif ml.ml_bool(ml.isa(g, 'chebfun2v')):
            nG = ml.ml_getfield(g, 'nComponents')
            h = g
            gc = ml.ml_getfield(g, 'components')
            for jj in ml.ml_iter(ml.ml_colon(1, nG)):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(h, 'components'), ml.ml_times(f, ml.ml_cell_get(gc, jj)), jj)
                h = ml.ml_setfield(h, 'components', _nested_tmp)
        else:
            ml.error('CHEBFUN:SEPARABLEAPPROX:mtimes:unknown', ml.ml_horzcat("Undefined function 'mtimes' for input arguments of type %s ", 'and %s.'), ml.class_(f), ml.class_(g))
    else:
        h = ml.ml_transpose(ml.ml_mtimes(ml.ml_transpose(g), ml.ml_transpose(f)))
    return h
