"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigspec/multmat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigspec = LazySymbol('chebfun_target.translated.trigspec._class', 'trigspec')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def multmat(N: Any = _UNSET, f: Any = _UNSET) -> Any:
    M = ml.ml_empty()
    if ml.ml_bool(ml.isa(f, 'chebfun')):
        a = ml.get(f, 'coeffs')
    elif ml.ml_bool(ml.isa(f, 'bndfun')):
        a = ml.get(f, 'coeffs')
    elif ml.ml_bool(ml.isa(f, 'double')):
        a = f
    else:
        ml.error('TRIGSPEC:ARGIN:TYPE', 'Unrecognised 2nd argument.')
    if ml.ml_bool(ml.ml_eq(ml.numel(a), 1)):
        M = ml.ml_mtimes(a, ml.speye(N))
        return M
    if ml.ml_bool(ml.ml_eq(ml.mod(ml.length(a), 2), 0)):
        a = ml.ml_vertcat(ml.ml_mrdivide(ml.ml_get(a, 1), 2), ml.ml_get(a, ml.ml_colon(2, ml.ml_end(a, 0, 1))), ml.ml_mrdivide(ml.ml_get(a, 1), 2))
    Na = ml.ml_add(ml.floor(ml.ml_mrdivide(ml.numel(a), 2)), 1)
    if ml.ml_bool(ml.ml_lt(Na, N)):
        col = ml.ml_vertcat(ml.ml_get(a, ml.ml_colon(Na, ml.ml_end(a, 0, 1), 1)), ml.zeros(ml.ml_sub(N, Na), 1))
        row = ml.ml_vertcat(ml.ml_get(a, ml.ml_colon(Na, 1, ml.ml_neg(1))), ml.zeros(ml.ml_sub(N, Na), 1))
    else:
        col = ml.ml_get(a, ml.ml_colon(Na, ml.ml_add(ml.ml_sub(ml.ml_end(a, 0, 1), Na), N), 1))
        row = ml.ml_get(a, ml.ml_colon(Na, ml.ml_add(ml.ml_sub(Na, N), 1), ml.ml_neg(1)))
    M = trigspec.sptoeplitz(col, row)
    return M
