"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/horner.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def horner(x: Any = _UNSET, c: Any = _UNSET, isReal: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (x, c, isReal) if _a is not _UNSET])
    y = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        isReal = ml.false
    if ml.ml_bool(ml.ml_gt(ml.size(x, 2), 1)):
        ml.warning('CHEBFUN:TRIGTECH:horner:xDim', 'Evaluation points should be a column vector.')
        x = ml.ml_get(x, ml.ML_COLON)
    scalarValued = ml.ml_eq(ml.size(c, 2), 1)
    if ml.ml_bool((ml.ml_bool(scalarValued) and ml.ml_bool(ml.all(isReal)))):
        y = horner_scl_real(x, c)
    elif ml.ml_bool((ml.ml_bool(ml.ml_not(scalarValued)) and ml.ml_bool(ml.all(isReal)))):
        y = horner_vec_real(x, c)
    elif ml.ml_bool((ml.ml_bool(scalarValued) and ml.ml_bool(ml.ml_not(ml.all(isReal))))):
        y = horner_scl_cmplx(x, c)
    else:
        y = horner_vec_cmplx(x, c)
        y = ml.ml_set_cow(y, ml.real(ml.ml_get(y, ml.ML_COLON, isReal)), ml.ML_COLON, isReal)
    return y

def horner_scl_cmplx(x: Any = _UNSET, c: Any = _UNSET) -> Any:
    q = ml.ml_empty()
    N = ml.size(c, 1)
    if ml.ml_bool(ml.ml_eq(N, 1)):
        q = ml.ml_mtimes(ml.ones(ml.size(x, 1), 1), ml.ml_get(c, N))
        return q
    z = ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x))
    q = ml.ml_get(c, N)
    for j in ml.ml_iter(ml.ml_colon(ml.ml_sub(N, 1), 2, ml.ml_neg(1))):
        q = ml.ml_add(ml.ml_get(c, j), ml.ml_times(z, q))
    if ml.ml_bool(ml.ml_eq(ml.mod(N, 2), 1)):
        q = ml.ml_times(ml.exp(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(1j), ml.pi), ml.ml_sub(N, 1)), 2), x)), ml.ml_add(ml.ml_get(c, 1), ml.ml_times(z, q)))
    else:
        q = ml.ml_add(ml.ml_times(ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(1j), ml.pi), ml.ml_sub(ml.ml_mrdivide(N, 2), 1)), x)), q), ml.ml_mtimes(ml.cos(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(N, 2), ml.pi), x)), ml.ml_get(c, 1)))
    return q

def horner_vec_cmplx(x: Any = _UNSET, c: Any = _UNSET) -> Any:
    q = ml.ml_empty()
    nValsX = ml.size(x, 1)
    N = ml.size(c, 1)
    if ml.ml_bool(ml.ml_eq(N, 1)):
        q = ml.repmat(ml.ml_get(c, N, ml.ML_COLON), ml.ml_horzcat(nValsX, 1))
        return q
    z = ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x))
    numCols = ml.size(c, 2)
    if ml.ml_bool(ml.ml_gt(nValsX, 1)):
        z = ml.repmat(z, ml.ml_horzcat(1, numCols))
        e = ml.ones(nValsX, 1)
        q = ml.repmat(ml.ml_get(c, N, ml.ML_COLON), ml.ml_horzcat(nValsX, 1))
        for j in ml.ml_iter(ml.ml_colon(ml.ml_sub(N, 1), 2, ml.ml_neg(1))):
            q = ml.ml_add(ml.ml_mtimes(e, ml.ml_get(c, j, ml.ML_COLON)), ml.ml_times(z, q))
        if ml.ml_bool(ml.ml_eq(ml.mod(N, 2), 1)):
            q = ml.bsxfun(ml.ml_times, ml.exp(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(1j), ml.pi), ml.ml_sub(N, 1)), 2), x)), ml.ml_add(ml.ml_mtimes(e, ml.ml_get(c, 1, ml.ML_COLON)), ml.ml_times(z, q)))
        else:
            q = ml.ml_add(ml.bsxfun(ml.ml_times, ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(1j), ml.pi), ml.ml_sub(ml.ml_mrdivide(N, 2), 1)), x)), q), ml.ml_mtimes(ml.cos(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(N, 2), ml.pi), x)), ml.ml_get(c, 1, ml.ML_COLON)))
    else:
        q = ml.ml_get(c, N, ml.ML_COLON)
        for j in ml.ml_iter(ml.ml_colon(ml.ml_sub(N, 1), 2, ml.ml_neg(1))):
            q = ml.ml_add(ml.ml_mtimes(z, q), ml.ml_get(c, j, ml.ML_COLON))
        if ml.ml_bool(ml.ml_eq(ml.mod(N, 2), 1)):
            q = ml.ml_mtimes(ml.exp(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(1j), ml.pi), ml.ml_sub(N, 1)), 2), x)), ml.ml_add(ml.ml_times(z, q), ml.ml_get(c, 1, ml.ML_COLON)))
        else:
            q = ml.ml_add(ml.ml_mtimes(ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(1j), ml.pi), ml.ml_sub(ml.ml_mrdivide(N, 2), 1)), x)), q), ml.ml_mtimes(ml.cos(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(N, 2), ml.pi), x)), ml.ml_get(c, 1, ml.ML_COLON)))
    return q

def horner_scl_real(x: Any = _UNSET, c: Any = _UNSET) -> Any:
    q = ml.ml_empty()
    a = ml.ml_empty()
    b = ml.ml_empty()
    N = ml.size(c, 1)
    n = ml.ceil(ml.ml_mrdivide(ml.ml_add(N, 1), 2))
    c = ml.ml_get(c, ml.ml_colon(n, 1, ml.ml_neg(1)), ml.ML_COLON)
    a = ml.real(c)
    b = ml.imag(c)
    if ml.ml_bool(ml.ml_eq(ml.mod(N, 2), 0)):
        a = ml.ml_set_cow(a, ml.ml_mrdivide(ml.ml_get(a, n), 2), n)
        b = ml.ml_set_cow(b, 0, n)
    if ml.ml_bool(ml.ml_eq(N, 1)):
        q = ml.ml_mtimes(ml.ones(ml.size(x, 1), 1), a)
        return q
    u = ml.cos(ml.ml_mtimes(ml.pi, x))
    v = ml.sin(ml.ml_mtimes(ml.pi, x))
    co = ml.ml_get(a, n)
    si = ml.ml_get(b, n)
    for j in ml.ml_iter(ml.ml_colon(ml.ml_sub(n, 1), 2, ml.ml_neg(1))):
        temp = ml.ml_add(ml.ml_add(ml.ml_get(a, j), ml.ml_times(u, co)), ml.ml_times(v, si))
        si = ml.ml_sub(ml.ml_add(ml.ml_get(b, j), ml.ml_times(u, si)), ml.ml_times(v, co))
        co = temp
    q = ml.ml_add(ml.ml_get(a, 1), ml.ml_mtimes(2, ml.ml_add(ml.ml_times(u, co), ml.ml_times(v, si))))
    return q

def horner_vec_real(x: Any = _UNSET, c: Any = _UNSET) -> Any:
    q = ml.ml_empty()
    a = ml.ml_empty()
    b = ml.ml_empty()
    nValsX = ml.size(x, 1)
    N = ml.size(c, 1)
    numCols = ml.size(c, 2)
    n = ml.ceil(ml.ml_mrdivide(ml.ml_add(N, 1), 2))
    c = ml.ml_get(c, ml.ml_colon(n, 1, ml.ml_neg(1)), ml.ML_COLON)
    a = ml.real(c)
    b = ml.imag(c)
    e = ml.ones(nValsX, 1)
    if ml.ml_bool(ml.ml_eq(ml.mod(N, 2), 0)):
        a = ml.ml_set_cow(a, ml.ml_mrdivide(ml.ml_get(a, n, ml.ML_COLON), 2), n, ml.ML_COLON)
        b = ml.ml_set_cow(b, 0, n, ml.ML_COLON)
    if ml.ml_bool(ml.ml_eq(N, 1)):
        q = ml.ml_mtimes(e, a)
        return q
    u = ml.repmat(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.ml_horzcat(1, numCols))
    v = ml.repmat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.ml_horzcat(1, numCols))
    co = ml.ml_mtimes(e, ml.ml_get(a, n, ml.ML_COLON))
    si = ml.ml_mtimes(e, ml.ml_get(b, n, ml.ML_COLON))
    for j in ml.ml_iter(ml.ml_colon(ml.ml_sub(n, 1), 2, ml.ml_neg(1))):
        temp = ml.ml_add(ml.ml_add(ml.ml_mtimes(e, ml.ml_get(a, j, ml.ML_COLON)), ml.ml_times(u, co)), ml.ml_times(v, si))
        si = ml.ml_sub(ml.ml_add(ml.ml_mtimes(e, ml.ml_get(b, j, ml.ML_COLON)), ml.ml_times(u, si)), ml.ml_times(v, co))
        co = temp
    q = ml.ml_add(ml.ml_mtimes(e, ml.ml_get(a, 1, ml.ML_COLON)), ml.ml_mtimes(2, ml.ml_add(ml.ml_times(u, co), ml.ml_times(v, si))))
    return q
