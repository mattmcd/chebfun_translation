"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/denseSolve.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def denseSolve(N: Any = _UNSET, f: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET) -> Any:
    X = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, chebop2.checkBC, N, m, n)
    bctype = _out_0
    g = _out_1
    if ml.ml_bool((ml.ml_bool(isPoisson(N)) and ml.ml_bool(ml.ml_eq(bctype, 1)))):
        u = chebfun2.poisson(ml.ml_add(f, ml.ml_getfield(N, 'rhs')), g, m, n)
        X = ml.ml_dispatch('coeffs2', u, m, n)
    else:
        _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6, _out_7 = ml.ml_call_nargout(8, chebop2.discretize, N, f, m, n)
        CC = _out_0
        RHS = _out_1
        bb = _out_2
        gg = _out_3
        Px = _out_4
        Py = _out_5
        xsplit = _out_6
        ysplit = _out_7
        if ml.ml_bool(ml.ml_eq(ml.size(CC, 1), 1)):
            A = ml.ml_cell_get(CC, 1, 1)
            B = ml.ml_cell_get(CC, 1, 2)
            Y = ml.ml_mldivide(A, RHS)
            X = ml.ml_transpose(ml.ml_mldivide(B, ml.ml_transpose(Y)))
            X = imposeBoundaryConditions(X, bb, gg, Px, Py, m, n)
        elif ml.ml_bool(ml.ml_eq(ml.size(CC, 1), 2)):
            A = ml.ml_cell_get(CC, 1, 1)
            B = ml.ml_cell_get(CC, 1, 2)
            C = ml.ml_cell_get(CC, 2, 1)
            D = ml.ml_cell_get(CC, 2, 2)
            if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.min(ml.size(ml.ml_cell_get(bb, 1))), 1)) or ml.ml_bool(ml.ml_gt(ml.min(ml.size(ml.ml_cell_get(bb, 2))), 1)))) or ml.ml_bool(ml.ml_gt(ml.min(ml.size(ml.ml_cell_get(bb, 3))), 1)))) or ml.ml_bool(ml.ml_gt(ml.min(ml.size(ml.ml_cell_get(bb, 4))), 1)))):
                xsplit = 0
                ysplit = 0
            try:
                if ml.ml_bool((ml.ml_bool(xsplit) or ml.ml_bool(ysplit))):
                    X = chebop2.bartelsStewart(A, B, C, D, RHS, xsplit, ysplit)
                else:
                    X = ml.lyap(ml.ml_mldivide(C, A), ml.ml_transpose(ml.ml_mldivide(B, D)), ml.ml_neg(ml.ml_transpose(ml.ml_mldivide(B, ml.ml_transpose(ml.ml_mldivide(C, RHS))))))
            except Exception:
                X = chebop2.bartelsStewart(A, B, C, D, RHS, xsplit, ysplit)
            if ml.ml_bool(ml.ml_lt(ml.norm(ml.imag(X), ml.inf), ml.sqrt(ml.eps))):
                X = ml.real(X)
            X = imposeBoundaryConditions(X, bb, gg, Px, Py, m, n)
            if ml.ml_bool(ml.any(ml.ml_or(ml.isnan(ml.ml_get(X, ml.ML_COLON)), ml.isinf(ml.ml_get(X, ml.ML_COLON))))):
                ml.error('CHEBFUN:CHEBOP2:denseSolve:nanInf', 'Nonunique solution to PDE.')
        else:
            sz = ml.ml_mtimes(ml.size(ml.ml_cell_get(CC, 1, 1), 1), ml.size(ml.ml_cell_get(CC, 1, 2), 2))
            if ml.ml_bool(ml.ml_gt(sz, ml.ml_mpower(65, 2))):
                ml.error('CHEBFUN:CHEBOP2:denseSolve:unresolved1', 'Solution was unresolved on a 65 by 65 grid.')
            A = ml.spalloc(sz, sz, ml.ml_add(ml.ml_mtimes(m, sz), sz))
            for jj in ml.ml_iter(ml.ml_colon(1, ml.size(CC, 1))):
                A = ml.ml_add(A, ml.kron(ml.ml_cell_get(CC, jj, 2), ml.ml_cell_get(CC, jj, 1)))
            b = ml.ml_get(RHS, ml.ML_COLON)
            X = ml.ml_mldivide(A, b)
            if ml.ml_bool(ml.ml_gt(ml.max(ml.size(X)), 4000)):
                ml.error('CHEBFUN:CHEBOP2:denseSolve:unresolved2', 'Unresolved for n > 4000.')
            X = ml.reshape(X, ml.size(ml.ml_cell_get(CC, 1, 1), 1), ml.size(ml.ml_cell_get(CC, 1, 2), 2))
            X = imposeBoundaryConditions(X, bb, gg, Px, Py, m, n)
    return X

def imposeBoundaryConditions(X: Any = _UNSET, bb: Any = _UNSET, gg: Any = _UNSET, Px: Any = _UNSET, Py: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET) -> Any:
    if X is not _UNSET:
        X = ml.ml_copy(X)
    cs = ml.ml_add(ml.size(ml.ml_cell_get(bb, 3), 2), ml.size(ml.ml_cell_get(bb, 4), 2))
    rs = ml.ml_add(ml.size(ml.ml_cell_get(bb, 1), 2), ml.size(ml.ml_cell_get(bb, 2), 2))
    By = ml.ml_transpose(ml.ml_vertcat(ml.ml_transpose(ml.ml_cell_get(bb, 3)), ml.ml_transpose(ml.ml_cell_get(bb, 4))))
    Gy = ml.ml_transpose(ml.ml_vertcat(ml.ml_transpose(ml.ml_cell_get(gg, 3)), ml.ml_transpose(ml.ml_cell_get(gg, 4))))
    if ml.ml_bool(ml.ml_not(ml.isempty(By))):
        By = ml.ml_mtimes(ml.ml_transpose(Py), By)
        X12 = ml.ml_mldivide(ml.ml_transpose(ml.ml_get(By, ml.ml_colon(1, cs), ml.ML_COLON)), ml.ml_sub(ml.ml_transpose(ml.ml_get(Gy, ml.ml_colon(ml.ml_add(rs, 1), ml.ml_add(ml.size(X, 2), rs)), ml.ML_COLON)), ml.ml_mtimes(ml.ml_transpose(ml.ml_get(By, ml.ml_colon(ml.ml_add(cs, 1), ml.ml_add(ml.size(X, 1), cs)), ml.ML_COLON)), X)))
        X = ml.ml_vertcat(X12, X)
    Bx = ml.ml_transpose(ml.ml_vertcat(ml.ml_transpose(ml.ml_cell_get(bb, 1)), ml.ml_transpose(ml.ml_cell_get(bb, 2))))
    Gx = ml.ml_transpose(ml.ml_vertcat(ml.ml_transpose(ml.ml_cell_get(gg, 1)), ml.ml_transpose(ml.ml_cell_get(gg, 2))))
    if ml.ml_bool(ml.ml_not(ml.isempty(Bx))):
        Bx = ml.ml_mtimes(ml.ml_transpose(Px), Bx)
        X2 = ml.ml_transpose(ml.ml_mldivide(ml.ml_transpose(ml.ml_get(Bx, ml.ml_colon(1, rs), ml.ML_COLON)), ml.ml_sub(ml.ml_transpose(ml.ml_get(Gx, ml.ml_colon(1, ml.size(X, 1)), ml.ML_COLON)), ml.ml_mtimes(ml.ml_transpose(ml.ml_get(Bx, ml.ml_colon(ml.ml_add(rs, 1), ml.ml_add(ml.size(X, 2), rs)), ml.ML_COLON)), ml.ml_transpose(X)))))
        X = ml.ml_horzcat(X2, X)
    if ml.ml_bool(ml.ml_lt(ml.size(X, 1), m)):
        X = ml.ml_set_cow(X, 0, ml.ml_colon(ml.ml_add(ml.size(X, 1), 1), m), ml.ML_COLON)
    if ml.ml_bool(ml.ml_lt(ml.size(X, 2), n)):
        X = ml.ml_set_cow(X, 0, ml.ML_COLON, ml.ml_colon(ml.ml_add(ml.size(X, 2), 1), n))
    if ml.ml_bool(ml.ml_not(ml.isempty(Px))):
        X = ml.ml_mtimes(X, ml.ml_transpose(Px))
    if ml.ml_bool(ml.ml_not(ml.isempty(Py))):
        X = ml.ml_mtimes(Py, X)
    return X

def isPoisson(N: Any = _UNSET) -> Any:
    res = ml.ml_empty()
    op = ml.ml_getfield(N, 'coeffs')
    if ml.ml_bool(ml.iscell(op)):
        try:
            op = ml.cell2mat(op)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, op)
            m = _out_0
            n = _out_1
        except Exception:
            res = ml.false
            return res
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, op)
    m = _out_0
    n = _out_1
    res = (ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_ge(m, 3)) and ml.ml_bool(ml.ml_ge(n, 3)))) and ml.ml_bool(ml.ml_eq(ml.size(ml.find(op), 1), 2)))) and ml.ml_bool(ml.ml_eq(ml.ml_get(op, 3, 1), 1)))) and ml.ml_bool(ml.ml_eq(ml.ml_get(op, 1, 3), 1)))
    return res
