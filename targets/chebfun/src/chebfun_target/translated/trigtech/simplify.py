"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/simplify.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
standardChop = LazySymbol('chebfun_target.translated.standardChop', 'standardChop')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def simplify(f: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, tol) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.isempty(f)):
        return f
    if ml.ml_bool(ml.ml_not(ml.ml_getfield(f, 'ishappy'))):
        return f
    nold = ml.length(f)
    N = ml.max(17, ml.round(ml.ml_add(ml.ml_mtimes(nold, 1.25), 5)))
    f = ml.ml_dispatch('prolong', f, N)
    coeffs = ml.abs(ml.ml_get(ml.ml_getfield(f, 'coeffs', False), ml.ml_colon(ml.ml_end(ml.ml_getfield(f, 'coeffs', False), 0, 2), 1, ml.ml_neg(1)), ml.ML_COLON))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, coeffs)
    n = _out_0
    m = _out_1
    coeffs = trigtech.vals2coeffs(trigtech.coeffs2vals(coeffs))
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        p = trigtech.techPref()
        tol = ml.ml_getfield(p, 'chebfuneps')
    if ml.ml_bool(ml.ml_ne(ml.size(tol, 2), m)):
        tol = ml.ml_mtimes(ml.max(tol), ml.ones(1, m))
    isEven = ml.ml_eq(ml.mod(n, 2), 0)
    if ml.ml_bool(isEven):
        coeffs = ml.ml_vertcat(ml.ml_get(coeffs, n, ml.ML_COLON), ml.ml_add(ml.ml_get(coeffs, ml.ml_colon(ml.ml_sub(n, 1), ml.ml_add(ml.ml_mrdivide(n, 2), 1), ml.ml_neg(1)), ml.ML_COLON), ml.ml_get(coeffs, ml.ml_colon(1, ml.ml_sub(ml.ml_mrdivide(n, 2), 1)), ml.ML_COLON)), ml.ml_get(coeffs, ml.ml_mrdivide(n, 2), ml.ML_COLON))
    else:
        coeffs = ml.ml_vertcat(ml.ml_add(ml.ml_get(coeffs, ml.ml_colon(n, ml.ml_add(ml.ml_mrdivide(ml.ml_add(n, 1), 2), 1), ml.ml_neg(1)), ml.ML_COLON), ml.ml_get(coeffs, ml.ml_colon(1, ml.ml_sub(ml.ml_mrdivide(ml.ml_add(n, 1), 2), 1)), ml.ML_COLON)), ml.ml_get(coeffs, ml.ml_mrdivide(ml.ml_add(n, 1), 2), ml.ML_COLON))
    coeffs = ml.flipud(coeffs)
    coeffs = ml.ml_vertcat(ml.ml_get(coeffs, 1, ml.ML_COLON), ml.kron(ml.ml_get(coeffs, ml.ml_colon(2, ml.ml_end(coeffs, 0, 2)), ml.ML_COLON), ml.ml_vertcat(1, 1)))
    cutoff = 1
    for k in ml.ml_iter(ml.ml_colon(1, m)):
        cutoff = ml.max(cutoff, standardChop(ml.ml_get(coeffs, ml.ML_COLON, k), ml.ml_get(tol, k)))
    cutoff = ml.min(cutoff, nold)
    if ml.ml_bool(ml.ml_eq(ml.mod(cutoff, 2), 0)):
        cutoff = ml.ml_add(ml.ml_mrdivide(cutoff, 2), 1)
    else:
        cutoff = ml.ml_add(ml.ml_mrdivide(ml.ml_sub(cutoff, 1), 2), 1)
    coeffs = ml.ml_getfield(f, 'coeffs')
    if ml.ml_bool(isEven):
        coeffs = ml.ml_vertcat(ml.ml_mtimes(0.5, ml.ml_get(coeffs, 1, ml.ML_COLON)), ml.ml_get(coeffs, ml.ml_colon(2, n), ml.ML_COLON), ml.ml_mtimes(0.5, ml.ml_get(coeffs, 1, ml.ML_COLON)))
        n = ml.ml_add(n, 1)
    mid = ml.ml_mrdivide(ml.ml_add(n, 1), 2)
    f = ml.ml_setfield(f, 'coeffs', ml.ml_get(coeffs, ml.ml_colon(ml.ml_add(ml.ml_sub(mid, cutoff), 1), ml.ml_sub(ml.ml_add(mid, cutoff), 1)), ml.ML_COLON))
    f = ml.ml_setfield(f, 'values', trigtech.coeffs2vals(ml.ml_getfield(f, 'coeffs')))
    return f
