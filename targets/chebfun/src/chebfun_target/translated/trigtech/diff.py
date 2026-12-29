"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/diff.m via matlab-backends (NumPy)."""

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
        for j in ml.ml_iter(ml.ml_colon(1, k)):
            f = ml.ml_setfield(f, 'values', ml.diff(ml.ml_getfield(f, 'values'), 1, 2))
            f = ml.ml_setfield(f, 'coeffs', ml.diff(ml.ml_getfield(f, 'coeffs'), 1, 2))
            f = ml.ml_setfield(f, 'isReal', ml.ml_not(ml.logical(ml.diff(ml.ml_not(ml.ml_getfield(f, 'isReal'))))))
    return f

def diffContinuousDim(f: Any = _UNSET, k: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    v = ml.ml_empty()
    N = ml.size(ml.ml_getfield(f, 'coeffs'), 1)
    c = ml.ml_getfield(f, 'coeffs')
    if ml.ml_bool(ml.ml_eq(ml.mod(N, 2), 1)):
        waveNumber = ml.ml_transpose(ml.ml_colon(ml.ml_mrdivide(ml.ml_neg(ml.ml_sub(N, 1)), 2), ml.ml_mrdivide(ml.ml_sub(N, 1), 2)))
    else:
        waveNumber = ml.ml_transpose(ml.ml_colon(ml.ml_mrdivide(ml.ml_neg(N), 2), ml.ml_sub(ml.ml_mrdivide(N, 2), 1)))
    c = ml.bsxfun(ml.ml_times, c, ml.ml_power(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), waveNumber), k))
    v = f.coeffs2vals(c)
    v = ml.ml_set_cow(v, ml.real(ml.ml_get(v, ml.ML_COLON, ml.ml_getfield(f, 'isReal'))), ml.ML_COLON, ml.ml_getfield(f, 'isReal'))
    f = ml.ml_setfield(f, 'coeffs', c)
    f = ml.ml_setfield(f, 'values', v)
    return f
