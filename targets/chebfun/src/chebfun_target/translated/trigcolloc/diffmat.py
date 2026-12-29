"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigcolloc/diffmat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
_root_diffmat = LazySymbol('chebfun_target.translated.diffmat', 'diffmat')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diffmat(N: Any = _UNSET, m: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (N, m) if _a is not _UNSET])
    D = ml.ml_empty()
    column = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(N, 0)):
        D = ml.ml_empty()
        return D
    if ml.ml_bool(ml.ml_eq(N, 1)):
        D = 0
        return D
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        m = 1
    h = ml.ml_mrdivide(ml.ml_mtimes(2, ml.pi), N)
    if ml.ml_bool(ml.ml_eq(m, 0)):
        D = ml.eye(N)
        return D
    elif ml.ml_bool(ml.ml_eq(m, 1)):
        if ml.ml_bool(ml.mod(N, 2)):
            column = ml.ml_ctranspose(ml.ml_horzcat(0, ml.ml_mtimes(0.5, ml.csc(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_colon(1, ml.ml_sub(N, 1)), h), 2)))))
        else:
            column = ml.ml_ctranspose(ml.ml_horzcat(0, ml.ml_mtimes(0.5, ml.cot(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_colon(1, ml.ml_sub(N, 1)), h), 2)))))
        column = ml.ml_set_cow(column, ml.ml_neg(ml.ml_get(column, ml.ml_colon(2, ml.ml_end(column, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(column, 0, 1), 2))
        row = ml.ml_get(column, ml.ml_horzcat(1, ml.ml_colon(N, 2, ml.ml_neg(1))))
        D = ml.toeplitz(column, row)
    elif ml.ml_bool(ml.ml_eq(m, 2)):
        if ml.ml_bool(ml.mod(N, 2)):
            tmp = ml.ml_times(ml.csc(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_colon(1, ml.ml_sub(N, 1)), h), 2)), ml.cot(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_colon(1, ml.ml_sub(N, 1)), h), 2)))
            column = ml.ml_transpose(ml.ml_horzcat(ml.ml_sub(ml.ml_mrdivide(ml.ml_mrdivide(ml.ml_mpower(ml.pi, 2), 3), ml.ml_mpower(h, 2)), ml.ml_mrdivide(1, 12)), ml.ml_mtimes(0.5, tmp)))
        else:
            column = ml.ml_transpose(ml.ml_horzcat(ml.ml_add(ml.ml_mrdivide(ml.ml_mrdivide(ml.ml_mpower(ml.pi, 2), 3), ml.ml_mpower(h, 2)), ml.ml_mrdivide(1, 6)), ml.ml_mtimes(0.5, ml.ml_power(ml.csc(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_colon(1, ml.ml_sub(N, 1)), h), 2)), 2))))
        column = ml.ml_set_cow(column, ml.ml_neg(ml.ml_get(column, ml.ml_colon(1, ml.ml_end(column, 0, 1), 2))), ml.ml_colon(1, ml.ml_end(column, 0, 1), 2))
        D = ml.toeplitz(column)
    elif ml.ml_bool(ml.ml_eq(m, 3)):
        if ml.ml_bool(ml.mod(N, 2)):
            cscc = ml.csc(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_colon(1, ml.ml_sub(N, 1)), h), 2))
            cott = ml.cot(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_colon(1, ml.ml_sub(N, 1)), h), 2))
            column = ml.ml_horzcat(0, ml.ml_sub(ml.ml_add(ml.ml_times(ml.ml_mtimes(ml.ml_mrdivide(3, 8), cscc), ml.ml_power(cott, 2)), ml.ml_mtimes(ml.ml_mrdivide(3, 8), ml.ml_power(cscc, 3))), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mrdivide(ml.ml_mpower(ml.pi, 2), 2), ml.ml_mpower(h, 2)), cscc)))
        else:
            tmp = ml.ml_times(ml.ml_power(ml.csc(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_colon(1, ml.ml_sub(N, 1)), h), 2)), 2), ml.cot(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_colon(1, ml.ml_sub(N, 1)), h), 2)))
            column = ml.ml_transpose(ml.ml_horzcat(0, ml.ml_sub(ml.ml_mtimes(ml.ml_mrdivide(3, 4), tmp), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mrdivide(ml.ml_mpower(ml.pi, 2), 2), ml.ml_mpower(h, 2)), ml.cot(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_colon(1, ml.ml_sub(N, 1)), h), 2))))))
        column = ml.ml_set_cow(column, ml.ml_neg(ml.ml_get(column, ml.ml_colon(2, ml.ml_end(column, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(column, 0, 1), 2))
        row = ml.ml_get(column, ml.ml_horzcat(1, ml.ml_colon(N, 2, ml.ml_neg(1))))
        D = ml.toeplitz(column, row)
    elif ml.ml_bool(ml.ml_eq(m, 4)):
        cscc = ml.csc(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_colon(1, ml.ml_sub(N, 1)), h), 2))
        cott = ml.cot(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_colon(1, ml.ml_sub(N, 1)), h), 2))
        if ml.ml_bool(ml.mod(N, 2)):
            column = ml.ml_transpose(ml.ml_horzcat(ml.ml_sub(ml.ml_add(ml.ml_mrdivide(ml.ml_mrdivide(ml.ml_neg(ml.ml_mpower(ml.pi, 4)), 5), ml.ml_mpower(h, 4)), ml.ml_mrdivide(ml.ml_mrdivide(ml.ml_mpower(ml.pi, 2), 6), ml.ml_mpower(h, 2))), ml.ml_mrdivide(7, 240)), ml.ml_sub(ml.ml_add(ml.ml_times(ml.ml_mtimes(ml.ml_mrdivide(5, 4), ml.ml_power(cscc, 3)), cott), ml.ml_times(ml.ml_mtimes(ml.ml_mrdivide(1, 4), cscc), ml.ml_power(cott, 3))), ml.ml_times(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mpower(ml.pi, 2), ml.ml_mpower(h, 2)), cscc), cott))))
        else:
            column = ml.ml_transpose(ml.ml_horzcat(ml.ml_add(ml.ml_sub(ml.ml_mrdivide(ml.ml_mrdivide(ml.ml_neg(ml.ml_mpower(ml.pi, 4)), 5), ml.ml_mpower(h, 4)), ml.ml_mrdivide(ml.ml_mrdivide(ml.ml_mpower(ml.pi, 2), 3), ml.ml_mpower(h, 2))), ml.ml_mrdivide(1, 30)), ml.ml_sub(ml.ml_add(ml.ml_times(ml.ml_power(cscc, 2), ml.ml_power(cott, 2)), ml.ml_mtimes(0.5, ml.ml_power(cscc, 4))), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mpower(ml.pi, 2), ml.ml_mpower(h, 2)), ml.ml_power(cscc, 2)))))
        column = ml.ml_set_cow(column, ml.ml_neg(ml.ml_get(column, ml.ml_colon(1, ml.ml_end(column, 0, 1), 2))), ml.ml_colon(1, ml.ml_end(column, 0, 1), 2))
        D = ml.toeplitz(column)
    else:
        if ml.ml_bool(ml.mod(N, 2)):
            column = ml.ml_power(ml.ml_mtimes(1j, ml.ml_ctranspose(ml.ml_horzcat(ml.ml_colon(0, ml.ml_mrdivide(ml.ml_sub(N, 1), 2)), ml.ml_colon(ml.ml_mrdivide(ml.ml_neg(ml.ml_sub(N, 1)), 2), ml.ml_neg(1))))), m)
        else:
            column = ml.ml_power(ml.ml_mtimes(1j, ml.ml_ctranspose(ml.ml_horzcat(ml.ml_colon(0, ml.ml_sub(ml.ml_mrdivide(N, 2), 1)), 0, ml.ml_colon(ml.ml_add(ml.ml_mrdivide(ml.ml_neg(N), 2), 1), ml.ml_neg(1))))), m)
        D = ml.real(ml.ifft(ml.bsxfun(ml.ml_times, column, ml.fft(ml.eye(N)))))
    D = ml.ml_mtimes(ml.ml_mpower(ml.pi, m), D)
    return D
