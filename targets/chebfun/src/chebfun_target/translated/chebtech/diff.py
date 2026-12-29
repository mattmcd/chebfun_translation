"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/diff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diff(f: Any = _UNSET, k: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, k, dim) if _a is not _UNSET])
    if ml.ml_bool(ml.isempty(f)):
        return f
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(k)))):
        k = 1
    elif ml.ml_bool(ml.ml_eq(k, 0)):
        return f
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        dim = 1
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        f = diffContinuousDim(f, k)
    else:
        f = diffFiniteDim(f, k)
    return f

def diffFiniteDim(f: Any = _UNSET, k: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.ml_ge(k, ml.size(f, 2))):
        f = f.make()
    else:
        f = ml.ml_setfield(f, 'coeffs', ml.diff(ml.ml_getfield(f, 'coeffs'), k, 2))
    return f

def diffContinuousDim(f: Any = _UNSET, k: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    c = ml.ml_getfield(f, 'coeffs')
    n = ml.size(c, 1)
    if ml.ml_bool(ml.ml_ge(k, n)):
        f = f.make(ml.zeros(1, ml.size(f, 2)))
        return f
    for m in ml.ml_iter(ml.ml_colon(1, k)):
        c = computeDerCoeffs(c)
        n = ml.ml_sub(n, 1)
    f = ml.ml_setfield(f, 'coeffs', c)
    return f

def computeDerCoeffs(c: Any = _UNSET) -> Any:
    cout = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, c)
    n = _out_0
    m = _out_1
    cout = ml.zeros(ml.ml_sub(n, 1), m)
    w = ml.repmat(ml.ml_mtimes(2, ml.ml_ctranspose(ml.ml_colon(1, ml.ml_sub(n, 1)))), 1, m)
    v = ml.ml_times(w, ml.ml_get(c, ml.ml_colon(2, ml.ml_end(c, 0, 2)), ml.ML_COLON))
    cout = ml.ml_set_cow(cout, ml.cumsum(ml.ml_get(v, ml.ml_colon(ml.ml_sub(n, 1), 1, ml.ml_neg(2)), ml.ML_COLON), 1), ml.ml_colon(ml.ml_sub(n, 1), 1, ml.ml_neg(2)), ml.ML_COLON)
    cout = ml.ml_set_cow(cout, ml.cumsum(ml.ml_get(v, ml.ml_colon(ml.ml_sub(n, 2), 1, ml.ml_neg(2)), ml.ML_COLON), 1), ml.ml_colon(ml.ml_sub(n, 2), 1, ml.ml_neg(2)), ml.ML_COLON)
    cout = ml.ml_set_cow(cout, ml.ml_mtimes(0.5, ml.ml_get(cout, 1, ml.ML_COLON)), 1, ml.ML_COLON)
    return cout
