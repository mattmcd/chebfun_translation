"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/tucker.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def tucker(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(f)):
            varargout = ml.cell(1, _nargout)
            return ml.ml_unpack_varargout(varargout, _nargout)
        fCore = ml.ml_getfield(f, 'core')
        fCols = ml.ml_getfield(f, 'cols')
        fRows = ml.ml_getfield(f, 'rows')
        fTubes = ml.ml_getfield(f, 'tubes')
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell((fCore,))
        else:
            varargout = ml.ml_cell((fCore, fCols, fRows, fTubes))
        return ml.ml_unpack_varargout(varargout, _nargout)
