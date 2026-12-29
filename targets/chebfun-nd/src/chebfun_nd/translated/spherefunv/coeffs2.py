"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/coeffs2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def coeffs2(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(f)):
            varargout = ml.ml_cell()
            return ml.ml_unpack_varargout(varargout, _nargout)
        F1 = ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 1)
        F2 = ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 2)
        F3 = ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 3)
        if ml.ml_bool(ml.isempty(varargin)):
            varargout = ml.ml_cell_set(varargout, ml.ml_dispatch('coeffs2', F1), 1)
            varargout = ml.ml_cell_set(varargout, ml.ml_dispatch('coeffs2', F2), 2)
            varargout = ml.ml_cell_set(varargout, ml.ml_dispatch('coeffs2', F3), 3)
        else:
            varargout = ml.ml_cell_set(varargout, ml.ml_dispatch('coeffs2', F1, *(varargin[0] if varargin else ())), 1)
            varargout = ml.ml_cell_set(varargout, ml.ml_dispatch('coeffs2', F2, *(varargin[0] if varargin else ())), 2)
            varargout = ml.ml_cell_set(varargout, ml.ml_dispatch('coeffs2', F3, *(varargin[0] if varargin else ())), 3)
        return ml.ml_unpack_varargout(varargout, _nargout)
