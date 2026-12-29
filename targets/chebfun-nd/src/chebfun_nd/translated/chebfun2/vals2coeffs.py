"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/vals2coeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vals2coeffs(U: Any = _UNSET, S: Any = _UNSET, V: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (U, S, V) if _a is not _UNSET])
        varargout = ml.ml_cell()
        tech = chebfunpref().tech()
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            U = tech.vals2coeffs(U)
            U = ml.ml_transpose(tech.vals2coeffs(ml.ml_transpose(U)))
            varargout = ml.ml_cell((U,))
        elif ml.ml_bool(ml.ml_eq(_nargin, 3)):
            U = tech.vals2coeffs(U)
            V = tech.vals2coeffs(V)
            varargout = ml.ml_cell((U, S, V))
        else:
            ml.error('CHEBFUN:CHEBFUN2:vals2coeffs:inputs', 'The number of input arguments should be one or two.')
        return ml.ml_unpack_varargout(varargout, _nargout)
