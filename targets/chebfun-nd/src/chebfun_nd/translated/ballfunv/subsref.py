"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/subsref.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def subsref(F: Any = _UNSET, index: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if index is not _UNSET:
            index = ml.ml_copy(index)
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(F)):
            varargout = ml.ml_cell((ml.ml_empty(),))
            return ml.ml_unpack_varargout(varargout, _nargout)
        idx = ml.ml_getfield(ml.ml_get(index, 1), 'subs')
        _switch_val = ml.ml_getfield(ml.ml_get(index, 1), 'type')
        if ml.ml_switch_match(_switch_val, '.'):
            out = ml.get(F, idx)
            if ml.ml_bool(ml.ml_gt(ml.numel(index), 1)):
                index = ml.ml_set_cow(index, ml.ml_empty(), 1)
                out = ml.subsref(out, index)
            varargout = ml.ml_cell((out,))
        elif ml.ml_switch_match(_switch_val, '()'):
            if ml.ml_bool((ml.ml_bool(ml.isa(ml.ml_cell_get(idx, 1), 'double')) and ml.ml_bool(ml.ml_eq(ml.numel(idx), 1)))):
                Fc = ml.ml_getfield(F, 'comp')
                if ml.ml_bool(ml.all(ml.ml_eq(ml.ml_cell_get(idx, 1), 1))):
                    varargout = ml.ml_cell((ml.ml_cell_get(Fc, 1),))
                elif ml.ml_bool(ml.all(ml.ml_eq(ml.ml_cell_get(idx, 1), 2))):
                    varargout = ml.ml_cell((ml.ml_cell_get(Fc, 2),))
                elif ml.ml_bool(ml.all(ml.ml_eq(ml.ml_cell_get(idx, 1), 3))):
                    varargout = ml.ml_cell((ml.ml_cell_get(Fc, 3),))
                else:
                    ml.error('CHEBFUN:BALLFUNV:subsref:index', 'BALLFUNV only contains three components')
            else:
                Fc = ml.ml_getfield(F, 'comp')
                v1 = ml.subsref(ml.ml_cell_get(Fc, 1), index)
                v2 = ml.subsref(ml.ml_cell_get(Fc, 2), index)
                v3 = ml.subsref(ml.ml_cell_get(Fc, 3), index)
                varargout = ml.ml_cell((ml.ml_vertcat(v1, v2, v3),))
        else:
            ml.error('CHEBFUN:BALLFUNV:subsref:unexpectedType', ml.ml_horzcat('??? Unexpected index.type of ', ml.ml_getfield(ml.ml_get(index, 1), 'type')))
        if ml.ml_bool(ml.ml_gt(ml.numel(index), 1)):
            index = ml.ml_set_cow(index, ml.ml_empty(), 1)
            varargout = ml.ml_cell((ml.subsref(*ml.ml_cell_expand(varargout), index),))
        return ml.ml_unpack_varargout(varargout, _nargout)
