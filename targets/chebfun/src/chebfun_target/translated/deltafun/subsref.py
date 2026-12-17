"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/subsref.m via matlab-backends (NumPy)."""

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
            x = ml.ml_cell_get(idx, 1)
            varin = ml.ml_cell()
            if ml.ml_bool(ml.ml_eq(ml.length(idx), 2)):
                varin = ml.ml_cell((ml.ml_get(idx, 2),))
            elif ml.ml_bool(ml.ml_gt(ml.length(idx), 2)):
                ml.error('CHEBFUN:DELTAFUN:subsref:dimensions', 'Index exceeds chebfun dimensions.')
            if ml.ml_bool(ml.isnumeric(x)):
                out = ml.feval(f, x, *ml.ml_cell_expand(varin))
            elif ml.ml_bool(ml.isa(x, 'chebfun')):
                out = ml.compose(x, f)
            else:
                ml.error('CHEBFUN:DELTAFUN:subsref:nonnumeric', 'Cannot evaluate chebfun for non-numeric type.')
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
                    ml.error('CHEBFUN:DELTAFUN:subsref:badDomain', 'Invalid domain syntax.')
            elif ml.ml_bool(ml.ml_eq(ml.size(idx, 1), 1)):
                x = ml.cat(2, *ml.ml_cell_expand(idx))
                out = ml.ml_dispatch('restrict', f, x)
            else:
                ml.error('CHEBFUN:DELTAFUN:subsref:dimensions', 'Index exceeds chebfun dimensions.')
        else:
            ml.error('CHEBFUN:DELTAFUN:subsref:unexpectedType', ml.ml_horzcat('??? Unexpected index.type of ', ml.ml_getfield(ml.ml_get(index, 1), 'type')))
        varargout = ml.ml_cell((out,))
        return ml.ml_unpack_varargout(varargout, _nargout)
