"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/simplify.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
standardChop = LazySymbol('chebfun_target.translated.standardChop', 'standardChop')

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
    coeffs = ml.ml_getfield(f, 'coeffs')
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, coeffs)
    n = _out_0
    m = _out_1
    coeffs = chebtech2.vals2coeffs(chebtech2.coeffs2vals(coeffs))
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        p = chebtech.techPref()
        tol = ml.ml_getfield(p, 'chebfuneps')
    if ml.ml_bool(ml.ml_ne(ml.size(tol, 2), m)):
        tol = ml.ml_mtimes(ml.max(tol), ml.ones(1, m))
    cutoff = 1
    for k in ml.ml_iter(ml.ml_colon(1, m)):
        cutoff = ml.max(cutoff, standardChop(ml.ml_get(coeffs, ml.ML_COLON, k), ml.ml_get(tol, k)))
    cutoff = ml.min(cutoff, nold)
    f = ml.ml_setfield(f, 'coeffs', ml.ml_get(ml.ml_getfield(f, 'coeffs', False), ml.ml_colon(1, cutoff), ml.ML_COLON))
    return f
