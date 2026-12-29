"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/subsref.m via matlab-backends (NumPy)."""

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
        idx = ml.ml_getfield(ml.ml_get(index, 1), 'subs')
        _switch_val = ml.ml_getfield(ml.ml_get(index, 1), 'type')
        if ml.ml_switch_match(_switch_val, '()'):
            if ml.ml_bool(ml.ml_eq(ml.numel(idx), 3)):
                x = ml.ml_cell_get(idx, 1)
                y = ml.ml_cell_get(idx, 2)
                z = ml.ml_cell_get(idx, 3)
                if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(x)) or ml.ml_bool(ml.strcmpi(x, ':')))) and ml.ml_bool((ml.ml_bool(ml.isnumeric(y)) or ml.ml_bool(ml.strcmpi(y, ':')))))) and ml.ml_bool((ml.ml_bool(ml.isnumeric(z)) or ml.ml_bool(ml.strcmpi(z, ':')))))):
                    out = ml.feval(f, x, y, z)
                elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(x, 'chebfun')) and ml.ml_bool(ml.isa(y, 'chebfun')))) and ml.ml_bool(ml.isa(z, 'chebfun')))):
                    out = ml.compose(ml.ml_horzcat(x, y, z), f)
                elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(x, 'chebfun2')) and ml.ml_bool(ml.isa(y, 'chebfun2')))) and ml.ml_bool(ml.isa(z, 'chebfun2')))):
                    out = ml.compose(ml.ml_vertcat(x, y, z), f)
                elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(x, 'chebfun3')) and ml.ml_bool(ml.isa(y, 'chebfun3')))) and ml.ml_bool(ml.isa(z, 'chebfun3')))):
                    out = ml.compose(ml.ml_vertcat(x, y, z), f)
                else:
                    ml.error('CHEBFUN:CHEBFUN3:subsref:inputs3', 'Unrecognized inputs.')
                varargout = ml.ml_cell((out,))
            elif ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(ml.ml_cell_get(idx, 1), 'chebfun')) or ml.ml_bool(ml.isa(ml.ml_cell_get(idx, 1), 'chebfun2v')))) or ml.ml_bool(ml.isa(ml.ml_cell_get(idx, 1), 'chebfun3v')))) or ml.ml_bool(ml.isa(ml.ml_cell_get(idx, 1), 'spherefunv')))):
                out = ml.compose(ml.ml_cell_get(idx, 1), f)
                varargout = ml.ml_cell((out,))
            else:
                ml.error('CHEBFUN:CHEBFUN3:subsref:inputs', 'Can only evaluate at triples (X,Y,Z), a CHEBFUN with 3 columns, a CHEBFUN2V or a CHEBFUN3V.')
        elif ml.ml_switch_match(_switch_val, '.'):
            out = ml.get(f, idx)
            if ml.ml_bool(ml.ml_gt(ml.numel(index), 1)):
                index = ml.ml_set_cow(index, ml.ml_empty(), 1)
                out = ml.subsref(out, index)
            varargout = ml.ml_cell((out,))
        elif ml.ml_switch_match(_switch_val, '{}'):
            if ml.ml_bool(ml.ml_eq(ml.length(idx), 6)):
                out = ml.ml_dispatch('restrict', f, ml.ml_array(ml.ml_cell_get(idx, ml.ML_COLON)))
                varargout = ml.ml_cell((out,))
            else:
                ml.error('CHEBFUN:CHEBFUN3:subsref:dimensions', 'Index exceeds chebfun3 dimensions.')
        return ml.ml_unpack_varargout(varargout, _nargout)
