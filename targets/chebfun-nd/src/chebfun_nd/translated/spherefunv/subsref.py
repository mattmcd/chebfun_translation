"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/subsref.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def subsref(F: Any = _UNSET, ref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if ref is not _UNSET:
            ref = ml.ml_copy(ref)
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(F)):
            varargout = ml.ml_cell((ml.ml_empty(),))
            return ml.ml_unpack_varargout(varargout, _nargout)
        indx = ml.ml_getfield(ml.ml_get(ref, 1), 'subs')
        _switch_val = ml.ml_getfield(ml.ml_get(ref, 1), 'type')
        if ml.ml_switch_match(_switch_val, '.'):
            if ml.ml_bool(ml.ml_eq(ml.numel(ref), 1)):
                varargout = ml.ml_cell((ml.get(F, indx),))
            else:
                t2 = ml.ml_getfield(ml.ml_get(ref, 2), 'type')
                if ml.ml_bool(ml.strcmp(t2, '.')):
                    out = ml.get(F, indx, *ml.ml_cell_expand(ml.ml_getfield(ml.ml_get(ref, 2), 'subs')))
                else:
                    out = ml.get(F, indx)
                    out = ml.ml_get(out, ml.ml_cell_get(ml.ml_getfield(ml.ml_get(ref, 2), 'subs', False), ml.ML_COLON))
                if ml.ml_bool(ml.ml_gt(ml.numel(ref), 2)):
                    varargout = ml.ml_cell((ml.subsref(out, ml.ml_get(ref, ml.ml_colon(3, ml.ml_end(ref, 0, 1)))),))
                else:
                    varargout = ml.ml_cell((out,))
        elif ml.ml_switch_match(_switch_val, '()'):
            if ml.ml_bool(ml.ml_eq(ml.length(indx), 2)):
                lam = ml.ml_cell_get(indx, 1)
                th = ml.ml_cell_get(indx, 2)
                vals = ml.feval(F, lam, th)
                varargout = ml.ml_cell((vals,))
            elif ml.ml_bool(ml.ml_eq(ml.length(indx), 3)):
                x = ml.ml_cell_get(indx, 1)
                y = ml.ml_cell_get(indx, 2)
                z = ml.ml_cell_get(indx, 3)
                vals = ml.feval(F, x, y, z)
                varargout = ml.ml_cell((vals,))
            else:
                if ml.ml_bool(ml.isa(ml.ml_cell_get(indx, 1), 'double')):
                    if ml.ml_bool(ml.all(ml.ml_eq(ml.ml_cell_get(indx, 1), 1))):
                        varargout = ml.ml_get(ml.ml_getfield(F, 'components', False), 1)
                    elif ml.ml_bool(ml.all(ml.ml_eq(ml.ml_cell_get(indx, 1), 2))):
                        varargout = ml.ml_get(ml.ml_getfield(F, 'components', False), 2)
                    elif ml.ml_bool(ml.all(ml.ml_eq(ml.ml_cell_get(indx, 1), 3))):
                        varargout = ml.ml_get(ml.ml_getfield(F, 'components', False), 3)
                    else:
                        ml.error('SPHEREFUN:SPHEREFUNV:subsref:index', 'SPHEREFUNV only contains three components.')
        else:
            ml.error('SPHEREFUN:SPHEREFUNV:subsref:unexpectedType', ml.ml_horzcat('??? Unexpected index.type of ', ml.ml_getfield(index(1), 'type')))
        if ml.ml_bool(ml.ml_gt(ml.numel(ref), 1)):
            ref = ml.ml_set_cow(ref, ml.ml_empty(), 1)
            varargout = ml.ml_cell((ml.subsref(*ml.ml_cell_expand(varargout), ref),))
        return ml.ml_unpack_varargout(varargout, _nargout)
