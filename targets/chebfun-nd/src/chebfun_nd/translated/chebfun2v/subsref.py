"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/subsref.m via matlab-backends (NumPy)."""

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
            if ml.ml_bool(ml.ml_gt(ml.length(indx), 1)):
                x = ml.ml_cell_get(indx, 1)
                y = ml.ml_cell_get(indx, 2)
                if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(x)) or ml.ml_bool(ml.strcmpi(x, ':')))) and ml.ml_bool((ml.ml_bool(ml.isnumeric(y)) or ml.ml_bool(ml.strcmpi(y, ':')))))):
                    out = ml.feval(F, x, y)
                elif ml.ml_bool((ml.ml_bool(ml.isa(x, 'chebfun')) and ml.ml_bool(ml.isa(y, 'chebfun')))):
                    out = ml.compose(ml.ml_horzcat(x, y), F)
                elif ml.ml_bool((ml.ml_bool(ml.isa(x, 'chebfun2')) and ml.ml_bool(ml.isa(y, 'chebfun2')))):
                    out = ml.compose(ml.ml_vertcat(x, y), F)
                elif ml.ml_bool((ml.ml_bool(ml.isa(x, 'chebfun3')) and ml.ml_bool(ml.isa(y, 'chebfun3')))):
                    out = ml.compose(ml.ml_vertcat(x, y), F)
                else:
                    ml.error('CHEBFUN:CHEBFUN2V:subsref:input', 'Unrecognized input.')
                varargout = ml.ml_cell((out,))
            elif ml.ml_bool(ml.isa(ml.ml_cell_get(indx, 1), 'chebfun')):
                x = ml.ml_cell_get(indx, 1)
                if ml.ml_bool(ml.ml_eq(ml.size(x, 2), 1)):
                    out = ml.compose(ml.ml_horzcat(ml.real(x), ml.imag(x)), F)
                elif ml.ml_bool(ml.ml_eq(ml.size(x, 2), 2)):
                    out = ml.compose(ml.ml_horzcat(ml.ml_get(x, ml.ML_COLON, 1), ml.ml_get(x, ml.ML_COLON, 2)), F)
                else:
                    ml.error('CHEBFUN:CHEBFUN2:subsref:ChebfunSize', 'Can compose only with a CHEBFUN with values in C or R^2.')
                varargout = ml.ml_cell((out,))
            elif ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(ml.ml_cell_get(indx, 1), 'chebfun2')) or ml.ml_bool(ml.isa(ml.ml_cell_get(indx, 1), 'chebfun3')))) or ml.ml_bool(ml.isa(ml.ml_cell_get(indx, 1), 'diskfun')))) or ml.ml_bool(ml.isa(ml.ml_cell_get(indx, 1), 'spherefun')))):
                out = ml.compose(ml.ml_cell_get(indx, 1), F)
                varargout = ml.ml_cell((out,))
            elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(ml.ml_cell_get(indx, 1), 'chebfun2v')) or ml.ml_bool(ml.isa(ml.ml_cell_get(indx, 1), 'chebfun3v')))) or ml.ml_bool(ml.isa(ml.ml_cell_get(indx, 1), 'diskfunv')))):
                out = ml.compose(ml.ml_cell_get(indx, 1), F)
                varargout = ml.ml_cell((out,))
            else:
                if ml.ml_bool(ml.isa(ml.ml_cell_get(indx, 1), 'double')):
                    if ml.ml_bool(ml.all(ml.ml_eq(ml.ml_cell_get(indx, 1), 1))):
                        varargout = ml.ml_get(ml.ml_getfield(F, 'components', False), 1)
                    elif ml.ml_bool(ml.all(ml.ml_eq(ml.ml_cell_get(indx, 1), 2))):
                        varargout = ml.ml_get(ml.ml_getfield(F, 'components', False), 2)
                    elif ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(ml.ml_cell_get(indx, 1), 3))) and ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_get(ml.ml_getfield(F, 'components', False), 3)))))):
                        varargout = ml.ml_get(ml.ml_getfield(F, 'components', False), 3)
                    else:
                        ml.error('CHEBFUN:CHEBFUN2V:subsref:index', 'CHEBFUN2V only contains two/three components')
        else:
            ml.error('CHEBFUN:CHEBFUN2V:subsref:unexpectedType', ml.ml_horzcat('??? Unexpected index.type of ', ml.ml_getfield(index(1), 'type')))
        if ml.ml_bool(ml.ml_gt(ml.numel(ref), 1)):
            ref = ml.ml_set_cow(ref, ml.ml_empty(), 1)
            varargout = ml.ml_cell((ml.subsref(*ml.ml_cell_expand(varargout), ref),))
        return ml.ml_unpack_varargout(varargout, _nargout)
