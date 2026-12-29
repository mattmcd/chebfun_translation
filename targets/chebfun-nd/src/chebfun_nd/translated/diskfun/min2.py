"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/min2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
separableApprox = LazySymbol('chebfun_nd.translated.separableApprox._class', 'separableApprox')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def min2(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        loc = ml.ml_empty()
        out = ml.ml_empty()
        f = ml.ml_cell_get(varargin, 1)
        if ml.ml_bool(ml.isempty(f)):
            varargout = ml.ml_empty()
            return ml.ml_unpack_varargout(varargout, _nargout)
        f = ml.cart2pol(f, 'cdr')
        _cell_idx = ml.ml_colon(1, _nargout)
        out = ml.ml_cell_set(out, ml.ml_call_nargout(ml.ml_nargout_count(_cell_idx), separableApprox.min2, f), _cell_idx)
        if ml.ml_bool(ml.ml_eq(ml.numel(out), 1)):
            varargout = out
        else:
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_cell_get, out, ml.ML_COLON)
            val = _out_0
            loc = _out_1
            t = ml.ml_get(loc, 1)
            loc = ml.ml_set_cow(loc, ml.ml_times(ml.ml_get(loc, 2), ml.cos(t)), 1)
            loc = ml.ml_set_cow(loc, ml.ml_times(ml.ml_get(loc, 2), ml.sin(t)), 2)
            varargout = ml.ml_cell((val, loc))
        return ml.ml_unpack_varargout(varargout, _nargout)
