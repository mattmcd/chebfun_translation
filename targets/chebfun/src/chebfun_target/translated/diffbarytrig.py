"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/diffbarytrig.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diffbarytrig(zz: Any = _UNSET, zj: Any = _UNSET, fj: Any = _UNSET, wj: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    if varargin is not _UNSET:
        varargin = ml.ml_copy(varargin)
    d = ml.ml_empty()
    D = ml.ml_empty()
    D1 = ml.ml_empty()
    DR = ml.ml_empty()
    rp = ml.ml_empty()
    form = 'odd'
    N = 1
    while ml.ml_bool(ml.ml_not(ml.isempty(varargin))):
        ml.isinteger(ml.ml_cell_get(varargin, 1))
        if ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'even', 4)):
            form = 'even'
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), 1)
        elif ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'odd', 3)):
            form = 'odd'
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), 1)
        elif ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, 1))):
            N = ml.ml_cell_get(varargin, 1)
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), 1)
            if ml.ml_bool(ml.ml_eq(N, 0)):
                ml.error('Use revaltrig.m for function evaluation')
    m = ml.numel(zj)
    npts = ml.numel(zz)
    zv = ml.ml_get(zz, ml.ML_COLON)
    zvp = ml.ml_sub(zv, ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), ml.floor(ml.real(ml.ml_mrdivide(zv, ml.ml_mtimes(2, ml.pi))))))
    if ml.ml_bool(ml.strcmp(form, 'even')):
        cst = (lambda z: ml.cot(z))
    elif ml.ml_bool(ml.strcmp(form, 'odd')):
        cst = (lambda z: ml.csc(z))
    CC = ml.ml_get(cst, ml.ml_mrdivide(ml.bsxfun(ml.ml_sub, zvp, ml.ml_transpose(zj)), 2))
    rpDen = ml.ml_mtimes(CC, wj)
    rn = ml.ml_rdivide(ml.ml_mtimes(CC, ml.ml_times(wj, fj)), ml.ml_mtimes(CC, wj))
    rp = ml.zeros(npts, ml.ml_add(N, 1))
    D = ml.zeros(m, m, ml.ml_add(N, 1))
    D = ml.ml_set_cow(D, ml.eye(m), ml.ML_COLON, ml.ML_COLON, 1)
    rp = ml.ml_set_cow(rp, rn, ml.ML_COLON, 1)
    for p in ml.ml_iter(ml.ml_colon(1, N)):
        DR = ml.zeros(npts, m, p)
        q = ml.permute(ml.ml_colon(0, ml.ml_sub(p, 1)), ml.ml_horzcat(1, 3, 2))
        DR = ml.ml_set_cow(DR, ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_rdivide(ml.factorial(p), ml.ml_times(ml.factorial(q), ml.factorial(ml.ml_sub(p, q)))), ml.ml_power(2, ml.ml_sub(q, p))), diffCst(ml.ml_mrdivide(ml.ml_sub(zvp, ml.ml_transpose(zj)), 2), ml.ml_sub(p, q), form)), ml.ml_sub(ml.ml_times(ml.ml_dispatch('heaviside', ml.ml_sub(0.5, q)), ml.ml_transpose(fj)), ml.permute(ml.ml_get(rp, ml.ML_COLON, ml.ml_add(q, 1)), ml.ml_horzcat(1, 3, 2)))), ml.ml_transpose(wj)), ml.ML_COLON, ml.ML_COLON, ml.ml_add(q, 1))
        rp = ml.ml_set_cow(rp, ml.ml_rdivide(ml.sum(ml.sum(DR, 2), 3), rpDen), ml.ML_COLON, ml.ml_add(p, 1))
        q = ml.permute(ml.ml_colon(1, p), ml.ml_horzcat(1, 3, 2))
        firstSum = ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_rdivide(ml.ml_transpose(wj), wj), ml.sum(ml.bsxfun(ml.ml_times, ml.eye(m), ml.ml_get(D, ml.ML_COLON, ml.ML_COLON, ml.flip(ml.ml_colon(1, p)))), 2)), ml.ml_power(2, ml.ml_neg(q))), diffCstInv(ml.ml_mrdivide(ml.ml_sub(zj, zj), 2), q, form))
        secondSum = ml.ml_times(ml.ml_times(ml.ml_get(D, ml.ML_COLON, ml.ML_COLON, ml.flip(ml.ml_colon(1, p))), ml.ml_power(2, ml.ml_neg(q))), diffCstInv(ml.ml_mrdivide(ml.ml_sub(zj, ml.ml_transpose(zj)), 2), q, form))
        D1 = ml.ml_times(ml.ml_get(cst, ml.ml_mrdivide(ml.ml_sub(zj, ml.ml_transpose(zj)), 2)), ml.sum(ml.ml_times(ml.ml_rdivide(ml.factorial(p), ml.ml_times(ml.factorial(q), ml.factorial(ml.ml_sub(p, q)))), ml.ml_sub(firstSum, secondSum)), 3))
        D1 = ml.ml_set_cow(D1, 0, ml.ml_colon(1, ml.ml_mpower(m, 2), ml.ml_add(m, 1)))
        D1 = ml.ml_sub(D1, ml.diag(ml.sum(ml.ml_get(D1, ml.ML_COLON, ml.ML_COLON), 2)))
        D = ml.ml_set_cow(D, D1, ml.ML_COLON, ml.ML_COLON, ml.ml_add(p, 1))
    ii = ml.find(ml.isnan(ml.ml_get(rp, ml.ML_COLON, ml.ml_add(N, 1))))
    DZJ = ml.ml_mtimes(ml.ml_get(D, ml.ML_COLON, ml.ML_COLON, ml.ml_end(D, 2, 3)), fj)
    for jj in ml.ml_iter(ml.ml_colon(1, ml.length(ii))):
        if ml.ml_bool((ml.ml_bool(ml.isnan(ml.ml_get(zvp, ml.ml_get(ii, jj)))) or ml.ml_bool(ml.ml_not(ml.any(ml.ml_eq(ml.ml_get(zvp, ml.ml_get(ii, jj)), zj)))))):
            pass
        else:
            rp = ml.ml_set_cow(rp, ml.ml_get(DZJ, ml.ml_eq(ml.ml_get(zvp, ml.ml_get(ii, jj)), zj)), ml.ml_get(ii, jj), ml.ml_add(N, 1))
    rp = ml.ml_set_cow(rp, 0, ml.isinf(ml.real(ml.ml_mrdivide(zvp, 1j))), ml.ml_add(N, 1))
    d = ml.reshape(ml.ml_get(rp, ml.ML_COLON, ml.ml_add(N, 1)), ml.size(zz))
    return d

def diffCot(t: Any = _UNSET, n: Any = _UNSET) -> Any:
    d = ml.ml_empty()
    P = ml.ml_empty()
    inds0 = ml.ml_empty()
    inds1 = ml.ml_empty()
    inds2 = ml.ml_empty()
    inds3 = ml.ml_empty()
    x = ml.tan(ml.ml_add(t, ml.ml_mrdivide(ml.pi, 2)))
    Psz = ml.ml_horzcat(ml.size(x), ml.ml_add(ml.max(n), 1))
    nDim = ml.numel(Psz)
    P = ml.zeros(Psz)
    inds1 = ml.repmat(ml.ml_cell((':',)), nDim, 1)
    inds0 = ml.repmat(ml.ml_cell((1,)), nDim, 1)
    inds2 = inds1
    inds3 = inds1
    inds1 = ml.ml_cell_set(inds1, 1, nDim)
    P = ml.ml_set_cow(P, ml.ml_neg(x), ml.ml_cell_get(inds1, ml.ML_COLON))
    for k in ml.ml_iter(ml.ml_colon(0, ml.ml_sub(ml.max(n), 1))):
        inds0 = ml.ml_cell_set(inds0, ml.ml_add(k, 1), ml.numel(Psz))
        l = ml.reshape(ml.ml_ctranspose(ml.ml_colon(0, k)), *ml.ml_cell_expand(inds0))
        inds1 = ml.ml_cell_set(inds1, ml.ml_add(k, 2), nDim)
        inds2 = ml.ml_cell_set(inds2, ml.ml_add(l, 1), nDim)
        inds3 = ml.ml_cell_set(inds3, ml.ml_sub(ml.ml_add(1, k), l), nDim)
        P = ml.ml_set_cow(P, ml.ml_sub(ml.ml_neg(ml.sum(ml.ml_times(ml.ml_times(ml.ml_rdivide(ml.factorial(k), ml.ml_times(ml.factorial(l), ml.factorial(ml.ml_sub(k, l)))), ml.ml_get(P, ml.ml_cell_get(inds2, ml.ML_COLON))), ml.ml_get(P, ml.ml_cell_get(inds3, ml.ML_COLON))), ml.numel(Psz))), ml.ml_dispatch('heaviside', ml.ml_sub(ml.eps, k))), ml.ml_cell_get(inds1, ml.ML_COLON))
    inds1 = ml.ml_cell_set(inds1, ml.ml_add(n, 1), nDim)
    d = ml.ml_get(P, ml.ml_cell_get(inds1, ml.ML_COLON))
    return d

def diffCsc(t: Any = _UNSET, n: Any = _UNSET) -> Any:
    d = ml.ml_empty()
    d = ml.ml_sub(ml.ml_times(ml.ml_power(0.5, n), diffCot(ml.ml_mrdivide(t, 2), n)), diffCot(t, n))
    return d

def diffSin(t: Any = _UNSET, n: Any = _UNSET) -> Any:
    d = ml.ml_empty()
    d = ml.sin(ml.ml_add(t, ml.ml_mrdivide(ml.ml_mtimes(n, ml.pi), 2)))
    return d

def diffTan(t: Any = _UNSET, n: Any = _UNSET) -> Any:
    d = ml.ml_empty()
    d = ml.ml_neg(diffCot(ml.ml_sub(t, ml.ml_mrdivide(ml.pi, 2)), n))
    return d

def diffCstInv(t: Any = _UNSET, n: Any = _UNSET, form: Any = _UNSET) -> Any:
    d = ml.ml_empty()
    if ml.ml_bool(ml.strcmp(form, 'even')):
        d = diffTan(t, n)
    elif ml.ml_bool(ml.strcmp(form, 'odd')):
        d = diffSin(t, n)
    return d

def diffCst(t: Any = _UNSET, n: Any = _UNSET, form: Any = _UNSET) -> Any:
    d = ml.ml_empty()
    if ml.ml_bool(ml.strcmp(form, 'even')):
        d = diffCot(t, n)
    elif ml.ml_bool(ml.strcmp(form, 'odd')):
        d = diffCsc(t, n)
    return d
