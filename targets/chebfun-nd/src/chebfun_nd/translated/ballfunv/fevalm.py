"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/fevalm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fevalm(f: Any = _UNSET, r: Any = _UNSET, lambda_: Any = _UNSET, theta: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(f)):
            varargout = ml.ml_cell()
            return ml.ml_unpack_varargout(varargout, _nargout)
        F = ml.ml_getfield(f, 'comp')
        valsX = ml.ml_dispatch('fevalm', ml.ml_cell_get(F, 1), r, lambda_, theta)
        valsY = ml.ml_dispatch('fevalm', ml.ml_cell_get(F, 2), r, lambda_, theta)
        valsZ = ml.ml_dispatch('fevalm', ml.ml_cell_get(F, 3), r, lambda_, theta)
        varargout = ml.ml_cell((valsX, valsY, valsZ))
        return ml.ml_unpack_varargout(varargout, _nargout)
