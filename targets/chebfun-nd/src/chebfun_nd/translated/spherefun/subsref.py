"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/subsref.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
separableApprox = LazySymbol('chebfun_nd.translated.separableApprox._class', 'separableApprox')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def subsref(f: Any = _UNSET, index: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        idx = ml.ml_getfield(ml.ml_get(index, 1), 'subs')
        if ml.ml_bool(ml.strcmp(ml.ml_getfield(ml.ml_get(index, 1), 'type'), '()')):
            x = ml.ml_cell_get(idx, 1)
            if ml.ml_bool(ml.ml_eq(ml.length(idx), 3)):
                y = ml.ml_cell_get(idx, 2)
                z = ml.ml_cell_get(idx, 3)
                out = ml.feval(f, x, y, z)
                varargout = ml.ml_cell((out,))
            elif ml.ml_bool(ml.ml_eq(ml.length(idx), 2)):
                out = separableApprox.subsref(f, index)
                varargout = ml.ml_cell((out,))
            else:
                ml.error('CHEBFUN:SPHEREFUN:subsref:inputs', 'Can only evaluate spherefuns at (X,Y,Z) or (LAM,TH)')
        elif ml.ml_bool(ml.strcmp(ml.ml_getfield(ml.ml_get(index, 1), 'type'), '()')):
            if ml.ml_bool(ml.ml_eq(ml.numel(idx), 4)):
                varargout = ml.ml_cell((ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_cell_get(idx, 1), ml.ml_cell_get(idx, 2), ml.ml_cell_get(idx, 3), ml.ml_cell_get(idx, 4))),))
            else:
                ml.error('CHEBFUN:SPHEREFUN:SUBSREF:restrict', 'Restriction domain is given by four corners')
        else:
            _cell_idx = ml.ml_colon(1, _nargout)
            varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(ml.ml_nargout_count(_cell_idx), separableApprox.subsref, f, index), _cell_idx)
        return ml.ml_unpack_varargout(varargout, _nargout)
