"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/median.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
separableApprox = LazySymbol('chebfun_nd.translated.separableApprox._class', 'separableApprox')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def median(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        f = ml.ml_cell_get(varargin, 1)
        if ml.ml_bool(ml.isempty(f)):
            varargout = ml.ml_cell((ml.ml_empty(),))
            return ml.ml_unpack_varargout(varargout, _nargout)
        f = ml.cart2pol(f)
        _cell_idx = ml.ml_colon(1, _nargout)
        varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(ml.ml_nargout_count(_cell_idx), separableApprox.median, f, *ml.ml_as_csl(ml.ml_cell_get(varargin, ml.ml_colon(2, ml.ml_end(varargin, 0, 1))))), _cell_idx)
        return ml.ml_unpack_varargout(varargout, _nargout)
