"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/clearPeriodicBCs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def clearPeriodicBCs(N: Any = _UNSET, L: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if N is not _UNSET:
            N = ml.ml_copy(N)
        if L is not _UNSET:
            L = ml.ml_copy(L)
        if ml.ml_bool(ml.isempty(ml.ml_getfield(N, 'bc'))):
            pass
        elif ml.ml_bool((ml.ml_bool(ml.isa(ml.ml_getfield(N, 'bc'), 'char')) and ml.ml_bool(ml.strcmpi(ml.ml_getfield(N, 'bc'), 'periodic')))):
            N = ml.ml_setfield(N, 'bc', ml.ml_empty())
            L = ml.ml_setfield(L, 'constraint', ml.ml_empty())
            L = ml.ml_setfield(L, 'continuity', ml.ml_empty())
        else:
            ml.error('CHEBFUN:CHEBOP:clearPeriodicBCs:nonperiodic', 'TRIGCOLLOC only works with periodic boundary conditions.')
        return ml.ml_return_n(_nargout, N, L)
