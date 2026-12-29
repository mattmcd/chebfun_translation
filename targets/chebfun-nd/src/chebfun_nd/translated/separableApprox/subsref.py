"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/subsref.m via matlab-backends (NumPy)."""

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
            if ml.ml_bool(ml.ml_eq(ml.length(idx), 2)):
                y = ml.ml_cell_get(idx, 2)
            elif ml.ml_bool(ml.isa(x, 'chebfun')):
                if ml.ml_bool(ml.ml_eq(ml.size(x, 2), 1)):
                    out = ml.compose(ml.ml_horzcat(ml.real(x), ml.imag(x)), f)
                elif ml.ml_bool(ml.ml_eq(ml.size(x, 2), 2)):
                    out = ml.compose(ml.ml_horzcat(ml.ml_get(x, ml.ML_COLON, 1), ml.ml_get(x, ml.ML_COLON, 2)), f)
                else:
                    ml.error('CHEBFUN:CHEBFUN2:subsref:ChebfunSize', 'Can compose only with a CHEBFUN with values in C or R^2.')
                varargout = ml.ml_cell((out,))
                return ml.ml_unpack_varargout(varargout, _nargout)
            elif ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(x, 'chebfun2')) or ml.ml_bool(ml.isa(x, 'chebfun3')))) or ml.ml_bool(ml.isa(x, 'diskfun')))) or ml.ml_bool(ml.isa(x, 'spherefun')))):
                out = ml.compose(x, f)
                varargout = ml.ml_cell((out,))
                return ml.ml_unpack_varargout(varargout, _nargout)
            elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(x, 'chebfun2v')) or ml.ml_bool(ml.isa(x, 'chebfun3v')))) or ml.ml_bool(ml.isa(x, 'diskfunv')))):
                out = ml.compose(x, f)
                varargout = ml.ml_cell((out,))
                return ml.ml_unpack_varargout(varargout, _nargout)
            elif ml.ml_bool(ml.ml_eq(ml.length(idx), 1)):
                if ml.ml_bool((ml.ml_bool(ml.isreal(f)) and ml.ml_bool(ml.isreal(ml.ml_cell_get(idx, 1))))):
                    ml.error('SEPARABLEAPPROX:SUBSREF:REAL', 'Object is a function of two real variables.')
                else:
                    x = ml.real(ml.ml_cell_get(idx, 1))
                    y = ml.imag(ml.ml_cell_get(idx, 1))
                    out = ml.feval(f, x, y)
                    varargout = ml.ml_cell((out,))
                    return ml.ml_unpack_varargout(varargout, _nargout)
            else:
                ml.error('CHEBFUN:SEPARABLEAPPROX:subsref:inputs', 'Can only evaluate at functions (X,Y)')
            if ml.ml_bool((ml.ml_bool(ml.strcmp(y, ':')) and ml.ml_bool(ml.strcmp(x, ':')))):
                out = f
            elif ml.ml_bool((ml.ml_bool(ml.strcmp(y, ':')) and ml.ml_bool(ml.isnumeric(x)))):
                out = ml.feval(f, x, ':')
            elif ml.ml_bool((ml.ml_bool(ml.strcmp(x, ':')) and ml.ml_bool(ml.isnumeric(y)))):
                out = ml.feval(f, ':', y)
            elif ml.ml_bool((ml.ml_bool(ml.isnumeric(x)) and ml.ml_bool(ml.isnumeric(y)))):
                out = ml.feval(f, x, y)
            elif ml.ml_bool((ml.ml_bool(ml.isa(x, 'chebfun')) and ml.ml_bool(ml.isa(y, 'chebfun')))):
                out = ml.compose(ml.ml_horzcat(x, y), f)
            elif ml.ml_bool((ml.ml_bool(ml.isa(x, 'chebfun2')) and ml.ml_bool(ml.isa(y, 'chebfun2')))):
                out = ml.compose(ml.ml_vertcat(x, y), f)
            elif ml.ml_bool((ml.ml_bool(ml.isa(x, 'chebfun3')) and ml.ml_bool(ml.isa(y, 'chebfun3')))):
                out = ml.compose(ml.ml_vertcat(x, y), f)
            else:
                ml.error('CHEBFUN:SEPARABLEAPPROX:subsref:nonnumeric', 'Cannot evaluate chebfun2 for these inputs type.')
        elif ml.ml_switch_match(_switch_val, '.'):
            out = ml.get(f, idx)
            if ml.ml_bool(ml.ml_gt(ml.numel(index), 1)):
                index = ml.ml_set_cow(index, ml.ml_empty(), 1)
                out = ml.subsref(out, index)
        elif ml.ml_switch_match(_switch_val, '{}'):
            if ml.ml_bool(ml.ml_eq(ml.length(idx), 4)):
                out = ml.ml_dispatch('restrict', f, ml.ml_array(ml.ml_cell_get(idx, ml.ML_COLON)))
            else:
                ml.error('CHEBFUN:SEPARABLEAPPROX:subsref:dimensions', 'Index exceeds chebfun dimensions.')
        else:
            ml.error('CHEBFUN:SEPARABLEAPPROX:subsref:unexpectedType', ml.ml_horzcat('??? Unexpected index.type of ', ml.ml_getfield(ml.ml_get(index, 1), 'type')))
        varargout = ml.ml_cell((out,))
        return ml.ml_unpack_varargout(varargout, _nargout)
