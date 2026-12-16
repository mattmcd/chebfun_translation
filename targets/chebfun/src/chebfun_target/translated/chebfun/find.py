"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/find.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def find(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(f)):
            varargout = ml.ml_cell((ml.ml_empty(), ml.ml_empty()))
            return ml.ml_unpack_varargout(varargout, _nargout)
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.size(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 2), 1)) and ml.ml_bool(ml.ml_lt(_nargout, 2)))):
            ml.error('CHEBFUN:CHEBFUN:find:arrout', 'Use two output arguments for array-valued CHEBFUN objects.')
        x = ml.ml_empty()
        idx = ml.ml_empty()
        for j in ml.ml_iter(ml.ml_colon(1, ml.size(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 2))):
            fj = ml.ml_dispatch('extractColumns', f, j)
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(fj, 'funs')))):
                if ml.ml_bool(ml.ml_not(ml.ml_dispatch('iszero', ml.ml_cell_get(ml.ml_getfield(fj, 'funs', False), k)))):
                    ml.error('CHEBFUN:CHEBFUN:find:infset', 'Nonzero locations are not a finite set.')
            xnew = ml.ml_get(ml.ml_getfield(fj, 'domain', False), ml.ml_ne(ml.ml_get(ml.ml_getfield(fj, 'pointValues', False), ml.ML_COLON, 1), 0))
            x = ml.ml_horzcat(x, xnew)
            idx = ml.ml_horzcat(idx, ml.repmat(j, ml.size(xnew)))
        if ml.ml_bool(ml.ml_eq(_nargout, 1)):
            if ml.ml_bool(ml.ml_not(ml.ml_getfield(f, 'isTransposed'))):
                x = ml.ml_transpose(x)
            varargout = ml.ml_cell((x,))
        else:
            if ml.ml_bool(ml.ml_not(ml.ml_getfield(f, 'isTransposed'))):
                varargout = ml.ml_cell((ml.ml_transpose(x), ml.ml_transpose(idx)))
            else:
                varargout = ml.ml_cell((ml.ml_transpose(idx), ml.ml_transpose(x)))
        return ml.ml_unpack_varargout(varargout, _nargout)
