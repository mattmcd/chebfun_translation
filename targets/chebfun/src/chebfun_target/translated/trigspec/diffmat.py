"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigspec/diffmat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
_root_diffmat = LazySymbol('chebfun_target.translated.diffmat', 'diffmat')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diffmat(N: Any = _UNSET, m: Any = _UNSET, flag: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (N, m, flag) if _a is not _UNSET])
    D = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        m = 1
    elif ml.ml_bool(ml.ml_lt(_nargin, 3)):
        flag = 0
    if ml.ml_bool(ml.ml_gt(m, 0)):
        if ml.ml_bool(ml.ml_eq(ml.mod(N, 2), 0)):
            if ml.ml_bool(ml.ml_eq(ml.mod(m, 2), 1)):
                D = ml.ml_mtimes(ml.ml_mpower(1j, m), ml.ml_power(ml.spdiags(ml.ml_ctranspose(ml.ml_horzcat(0, ml.ml_colon(ml.ml_add(ml.ml_mrdivide(ml.ml_neg(N), 2), 1), ml.ml_sub(ml.ml_mrdivide(N, 2), 1), 1))), 0, N, N), m))
                if ml.ml_bool(flag):
                    D = ml.ml_set_cow(D, ml.ml_mpower(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_neg(1j), N), 2), m), 1, 1)
            else:
                D = ml.ml_mtimes(ml.ml_mpower(1j, m), ml.ml_power(ml.spdiags(ml.ml_ctranspose(ml.ml_colon(ml.ml_mrdivide(ml.ml_neg(N), 2), ml.ml_sub(ml.ml_mrdivide(N, 2), 1), 1)), 0, N, N), m))
        else:
            D = ml.ml_mtimes(ml.ml_mpower(1j, m), ml.ml_power(ml.spdiags(ml.ml_ctranspose(ml.ml_colon(ml.ml_mrdivide(ml.ml_neg(ml.ml_sub(N, 1)), 2), ml.ml_mrdivide(ml.ml_sub(N, 1), 2), 1)), 0, N, N), m))
    elif ml.ml_bool(ml.ml_eq(m, 0)):
        D = ml.speye(N)
    return D
