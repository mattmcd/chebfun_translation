"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/uminus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def uminus(N: Any = _UNSET) -> Any:
    if N is not _UNSET:
        N = ml.ml_copy(N)
    A = ml.ml_empty()
    A = ml.ml_getfield(N, 'coeffs')
    if ml.ml_bool(ml.iscell(A)):
        for jj in ml.ml_iter(ml.ml_colon(1, ml.size(A, 1))):
            for kk in ml.ml_iter(ml.ml_colon(1, ml.size(A, 2))):
                A = ml.ml_cell_set(A, ml.ml_neg(ml.ml_cell_get(A, jj, kk)), jj, kk)
    else:
        A = ml.ml_neg(A)
    if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'lbc')))) or ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'rbc')))))) or ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'ubc')))))) or ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'dbc')))))):
        ml.warning('CHEBFUN:CHEBOP2:unimus:BCs', 'Operator has BCs. These were not negated.')
    N = ml.ml_setfield(N, 'coeffs', A)
    op = ml.ml_getfield(N, 'op')
    N = ml.ml_setfield(N, 'op', (lambda op=op: ml.ml_anon((lambda u: ml.ml_neg(ml.ml_get(op, u))), '@(u)-op(u)'))())
    return N
