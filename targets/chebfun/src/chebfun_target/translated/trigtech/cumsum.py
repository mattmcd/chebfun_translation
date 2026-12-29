"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/cumsum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cumsum(f: Any = _UNSET, m: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, m, dim) if _a is not _UNSET])
    if ml.ml_bool(ml.isempty(f)):
        return f
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(m)))):
        m = 1
    elif ml.ml_bool(ml.ml_eq(m, 0)):
        return f
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        dim = 1
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        f = cumsumContinuousDim(f, m)
    else:
        f = cumsumFiniteDim(f, m)
    return f

def cumsumContinuousDim(f: Any = _UNSET, m: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    c = ml.ml_empty()
    integrationFactor = ml.ml_empty()
    c = ml.ml_getfield(f, 'coeffs')
    numCoeffs = ml.size(c, 1)
    fIsEven = ml.ml_eq(ml.mod(numCoeffs, 2), 0)
    if ml.ml_bool(fIsEven):
        ind = ml.ml_add(ml.ml_mrdivide(numCoeffs, 2), 1)
    else:
        ind = ml.ml_mrdivide(ml.ml_add(numCoeffs, 1), 2)
    if ml.ml_bool(ml.any(ml.ml_gt(ml.abs(ml.ml_get(c, ind, ml.ML_COLON)), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.ml_dispatch('vscale', f)), ml.eps)))):
        ml.error('CHEBFUN:TRIGTECH:cumsum:meanNotZero', ml.ml_horzcat('Indefinite integrals are only possible for TRIGTECH objects ', 'with zero mean.'))
    if ml.ml_bool(fIsEven):
        c = ml.ml_set_cow(c, 0, ml.ml_add(ml.ml_mrdivide(numCoeffs, 2), 1), ml.ML_COLON)
        c = ml.ml_set_cow(c, ml.ml_mtimes(0.5, ml.ml_get(c, 1, ml.ML_COLON)), 1, ml.ML_COLON)
        c = ml.ml_vertcat(c, ml.ml_get(c, 1, ml.ML_COLON))
        highestDegree = ml.ml_mrdivide(numCoeffs, 2)
    else:
        c = ml.ml_set_cow(c, 0, ml.ml_mrdivide(ml.ml_add(numCoeffs, 1), 2), ml.ML_COLON)
        highestDegree = ml.ml_mrdivide(ml.ml_sub(numCoeffs, 1), 2)
    sumIndicies = ml.ml_transpose(ml.ml_colon(ml.ml_neg(highestDegree), highestDegree))
    integrationFactor = ml.ml_power(ml.ml_mrdivide(ml.ml_rdivide(ml.ml_neg(1j), sumIndicies), ml.pi), m)
    integrationFactor = ml.ml_set_cow(integrationFactor, 0, ml.ml_add(highestDegree, 1))
    c = ml.bsxfun(ml.ml_times, c, integrationFactor)
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.mod(m, 2), 1)) and ml.ml_bool(fIsEven))):
        c = ml.ml_set_cow(c, 0, 1, ml.ML_COLON)
        c = ml.ml_set_cow(c, 0, ml.ml_add(numCoeffs, 1), ml.ML_COLON)
    c = ml.ml_set_cow(c, ml.ml_neg(ml.sum(ml.bsxfun(ml.ml_times, c, ml.ml_power(ml.ml_neg(1), sumIndicies)))), ml.ml_add(highestDegree, 1), ml.ML_COLON)
    if ml.ml_bool(fIsEven):
        c = ml.ml_get(c, ml.ml_colon(1, ml.ml_sub(ml.ml_end(c, 0, 2), 1)), ml.ML_COLON)
    f = ml.ml_setfield(f, 'values', f.coeffs2vals(c))
    _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'values'), ml.real(ml.ml_get(ml.ml_getfield(f, 'values', False), ml.ML_COLON, ml.ml_getfield(f, 'isReal'))), ml.ML_COLON, ml.ml_getfield(f, 'isReal'))
    f = ml.ml_setfield(f, 'values', _nested_tmp)
    f = ml.ml_setfield(f, 'coeffs', c)
    f = ml.ml_dispatch('simplify', f)
    lval = ml.get(f, 'lval')
    _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'coeffs'), ml.ml_sub(ml.ml_get(ml.ml_getfield(f, 'coeffs', False), 1, ml.ML_COLON), lval), 1, ml.ML_COLON)
    f = ml.ml_setfield(f, 'coeffs', _nested_tmp)
    f = ml.ml_setfield(f, 'values', ml.bsxfun(ml.ml_sub, ml.ml_getfield(f, 'values'), lval))
    return f

def cumsumFiniteDim(f: Any = _UNSET, m: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    for k in ml.ml_iter(ml.ml_colon(1, m)):
        f = ml.ml_setfield(f, 'values', ml.cumsum(ml.ml_getfield(f, 'values'), 2))
        f = ml.ml_setfield(f, 'coeffs', ml.cumsum(ml.ml_getfield(f, 'coeffs'), 2))
    return f
