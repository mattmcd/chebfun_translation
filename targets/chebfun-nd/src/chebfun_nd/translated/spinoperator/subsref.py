"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinoperator/subsref.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def subsref(S: Any = _UNSET, index: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        idx = ml.ml_getfield(ml.ml_get(index, 1), 'subs')
        _switch_val = ml.ml_getfield(ml.ml_get(index, 1), 'type')
        if ml.ml_switch_match(_switch_val, '.'):
            out = ml.ml_getfield(S, str(idx))
            if ml.ml_bool(ml.ml_gt(ml.numel(index), 1)):
                out = ml.subsref(out, ml.ml_get(index, ml.ml_colon(2, ml.ml_end(index, 0, 1))))
            varargout = ml.ml_cell((out,))
        elif ml.ml_switch_match(_switch_val, '()'):
            varargout = ml.ml_cell((ml.feval(S, *ml.ml_cell_expand(idx)),))
        else:
            ml.error('SPINOPERATOR:subsref:indexType', ml.ml_horzcat('Unexpected index type encountered: ', ml.ml_getfield(ml.ml_get(index, 1), 'type')))
        return ml.ml_unpack_varargout(varargout, _nargout)
