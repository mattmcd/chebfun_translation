"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/subsref.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def subsref(f: Any = _UNSET, index: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if index is not _UNSET:
            index = ml.ml_copy(index)
        varargout = ml.ml_cell()
        idx = ml.ml_empty()
        idx = ml.ml_getfield(ml.ml_get(index, 1), 'subs')
        _switch_val = ml.ml_getfield(ml.ml_get(index, 1), 'type')
        if ml.ml_switch_match(_switch_val, '()'):
            isTransposed = ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')
            if ml.ml_bool(isTransposed):
                f = ml.ml_transpose(f)
                if ml.ml_bool(ml.ml_gt(ml.length(idx), 1)):
                    idx = ml.ml_set(idx, ml.ml_get(idx, ml.ml_horzcat(2, 1)), ml.ml_colon(1, 2))
            x = ml.ml_cell_get(idx, 1)
            numCols = ml.ml_dispatch('numColumns', f)
            columnIndex = ml.ml_colon(1, numCols)
            varIn = ml.ml_cell()
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.length(idx), 2)) and ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(idx, 2), ml.ml_cell(('left', 'right', '-', '+'))))))):
                varIn = ml.ml_cell((ml.ml_get(idx, 2),))
            elif ml.ml_bool(ml.ml_eq(ml.length(idx), 2)):
                if ml.ml_bool(ml.strcmp(ml.ml_cell_get(idx, 2), ':')):
                    pass
                elif ml.ml_bool(ml.ml_le(ml.max(ml.ml_cell_get(idx, 2)), ml.ml_get(columnIndex, ml.ml_end(columnIndex, 0, 1)))):
                    columnIndex = ml.ml_cell_get(idx, 2)
                    if ml.ml_bool(ml.ml_eq(ml.size(columnIndex, 2), 1)):
                        columnIndex = ml.ml_transpose(columnIndex)
                    if ml.ml_bool(ml.ml_gt(ml.size(columnIndex, 1), 1)):
                        ml.error('CHEBFUN:CHEBFUN:subsref:colidx', 'Column index must be a vector of integers.')
                elif ml.ml_bool(ml.ml_gt(ml.max(ml.ml_cell_get(idx, 2)), ml.ml_get(columnIndex, ml.ml_end(columnIndex, 0, 1)))):
                    ml.error('CHEBFUN:CHEBFUN:subsref:badsubscript', 'Index exceeds CHEBFUN dimensions.')
                elif ml.ml_bool(ml.isempty(ml.ml_cell_get(idx, 2))):
                    columnIndex = ml.ml_empty()
            elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.length(idx), 2)) and ml.ml_bool(ml.strcmp(ml.ml_cell_get(idx, 2), ':')))):
                pass
            elif ml.ml_bool(ml.ml_gt(ml.length(idx), 1)):
                ml.error('CHEBFUN:CHEBFUN:subsref:dimensions', 'Index exceeds CHEBFUN dimensions.')
            if ml.ml_bool(ml.isnumeric(x)):
                out = ml.feval(f, x, *ml.ml_cell_expand(varIn))
                evalPointCols = ml.size(x, 2)
                outCols = ml.bsxfun(ml.ml_add, ml.ml_add(ml.ml_mtimes(ml.ml_sub(columnIndex, 1), evalPointCols), 1), ml.ml_transpose(ml.ml_colon(0, ml.ml_sub(evalPointCols, 1), 1)))
                extraDims = ml.ml_sub(ml.ndims(x), 2)
                extraColons = ml.repmat(':', 1, extraDims)
                extraColons = ml.mat2cell(extraColons, 1, ml.ones(1, extraDims))
                out = ml.ml_get(out, ml.ML_COLON, ml.ml_get(outCols, ml.ML_COLON), ml.ml_cell_get(extraColons, ml.ML_COLON))
            elif ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(x, 'chebfun')) or ml.ml_bool(ml.isa(x, 'chebfun2')))) or ml.ml_bool(ml.isa(x, 'chebfun3')))) or ml.ml_bool(ml.isa(x, 'diskfun')))) or ml.ml_bool(ml.isa(x, 'spherefun')))):
                out = ml.compose(x, f)
            elif ml.ml_bool(ml.isequal(x, ':')):
                if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(columnIndex), ml.size(f, 2))) and ml.ml_bool(ml.all(ml.ml_eq(columnIndex, ml.ml_colon(1, ml.size(f, 2))))))):
                    out = f
                else:
                    out = ml.ml_dispatch('extractColumns', f, columnIndex)
            else:
                ml.error('CHEBFUN:CHEBFUN:subsref:nonnumeric', 'Cannot evaluate chebfun for non-numeric type.')
            if ml.ml_bool(isTransposed):
                out = ml.permute(out, ml.ml_horzcat(2, 1, ml.ml_colon(3, ml.ndims(out))))
            if ml.ml_bool(ml.ml_gt(ml.numel(index), 1)):
                out = ml.ml_dispatch('subsref', out, ml.ml_get(index, ml.ml_colon(2, ml.ml_end(index, 0, 1))))
        elif ml.ml_switch_match(_switch_val, '.'):
            out = ml.get(f, idx)
            if ml.ml_bool(ml.ml_gt(ml.numel(index), 1)):
                index = ml.ml_set(index, ml.ml_empty(), 1)
                out = ml.ml_dispatch('subsref', out, index)
        elif ml.ml_switch_match(_switch_val, '{}'):
            if ml.ml_bool(ml.ml_eq(ml.length(idx), 1)):
                if ml.ml_bool(ml.isequal(ml.ml_cell_get(idx, 1), ':')):
                    out = f
                else:
                    ml.error('CHEBFUN:CHEBFUN:subsref:badDomain', 'Invalid domain syntax.')
            elif ml.ml_bool(ml.ml_eq(ml.size(idx, 1), 1)):
                x = ml.cat(2, *ml.ml_cell_expand(idx))
                out = ml.ml_dispatch('restrict', f, x)
                out = ml.ml_dispatch('simplify', out)
            else:
                ml.error('CHEBFUN:CHEBFUN:subsref:dimensions', 'Index exceeds chebfun dimensions.')
        else:
            ml.error('CHEBFUN:CHEBFUN:subsref:unexpectedType', ml.ml_horzcat('??? Unexpected index.type of ', ml.ml_getfield(ml.ml_get(index, 1), 'type')))
        varargout = ml.ml_cell((out,))
        return ml.ml_unpack_varargout(varargout, _nargout)
