"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@coeffsDiscretization/sptoeplitz.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sptoeplitz(col: Any = _UNSET, row: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (col, row) if _a is not _UNSET])
    if col is not _UNSET:
        col = ml.ml_copy(col)
    if row is not _UNSET:
        row = ml.ml_copy(row)
    T = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        col = ml.ml_set_cow(col, ml.conj(ml.ml_get(col, 1)), 1)
        row = col
        col = ml.conj(col)
    else:
        if ml.ml_bool(ml.ml_ne(ml.ml_get(col, 1), ml.ml_get(row, 1))):
            ml.warning('MATLAB:sptoeplitz:DiagonalConflict', ml.ml_horzcat('First element of ', 'input column does not match first element of input row. ', '\\n         Column wins diagonal conflict.'))
    m = ml.length(ml.ml_get(col, ml.ML_COLON))
    n = ml.length(ml.ml_get(row, ml.ML_COLON))
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(m, 2e3)) and ml.ml_bool(ml.ml_lt(n, 2e3)))):
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.nnz(col), 1)) and ml.ml_bool(ml.ml_eq(ml.nnz(row), 1)))):
            Ic = ml.find(col)
            Ir = ml.find(row)
            if ml.ml_bool(ml.ml_eq(Ic, 1)):
                T = ml.spdiags(ml.ml_mtimes(ml.ml_get(col, Ic), ml.ones(m, 1)), 0, m, n)
            else:
                T = ml.spdiags(ml.ml_horzcat(ml.ml_mtimes(ml.ml_get(col, Ic), ml.ones(m, 1)), ml.ml_mtimes(ml.ml_get(row, Ir), ml.ones(n, 1))), ml.ml_horzcat(ml.ml_add(ml.ml_neg(Ic), 1), ml.ml_sub(Ir, 1)), m, n)
        else:
            T = ml.toeplitz(col, row)
            T = ml.sparse(T)
    else:
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.find, ml.ml_get(col, ml.ML_COLON))
        ic = _out_0
        jc = _out_1
        sc = _out_2
        row = ml.ml_set_cow(row, 0, 1)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.find, ml.ml_get(row, ml.ML_COLON))
        ir = _out_0
        jr = _out_1
        sr = _out_2
        d = ml.ml_vertcat(ml.ml_sub(ir, 1), ml.ml_sub(1, ic))
        B = ml.repmat(ml.ml_transpose(ml.ml_vertcat(sr, sc)), ml.min(m, n), 1)
        T = ml.spdiags(B, d, m, n)
    return T
