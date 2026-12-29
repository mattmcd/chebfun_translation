"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/discretize.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def discretize(N: Any = _UNSET, f: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, flag: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (N, f, m, n, flag) if _a is not _UNSET])
        CC = ml.ml_empty()
        rhs = ml.ml_empty()
        bb = ml.ml_empty()
        gg = ml.ml_empty()
        Px = ml.ml_empty()
        Py = ml.ml_empty()
        xsplit = ml.ml_empty()
        ysplit = ml.ml_empty()
        E = ml.ml_empty()
        U = ml.ml_empty()
        V = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 5)):
            flag = 0
        A = ml.ml_getfield(N, 'coeffs')
        rect = ml.ml_getfield(N, 'domain')
        pref = chebfunpref()
        tol = ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps')
        xorder = ml.ml_getfield(N, 'xorder')
        yorder = ml.ml_getfield(N, 'yorder')
        if ml.ml_bool(ml.iscell(A)):
            doesNotDependOnXorY = ml.all(ml.all(ml.cellfun(ml.isnumeric, ml.ml_getfield(N, 'coeffs'))))
            if ml.ml_bool(doesNotDependOnXorY):
                A = ml.ml_transpose(ml.cell2mat(A))
        if ml.ml_bool((ml.ml_bool(ml.isempty(ml.ml_getfield(N, 'V'))) or ml.ml_bool(ml.isempty(ml.ml_getfield(N, 'U'))))):
            if ml.ml_bool(ml.iscell(A)):
                counter = 1
                U = ml.cell(ml.size(A, 1), 1)
                V = ml.cell(ml.size(A, 2), 1)
                for jj in ml.ml_iter(ml.ml_colon(1, ml.size(A, 1))):
                    for kk in ml.ml_iter(ml.ml_colon(1, ml.size(A, 2))):
                        a = ml.ml_cell_get(A, jj, kk)
                        if ml.ml_bool(ml.isa(a, 'chebfun2')):
                            if ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_dispatch('vscale', a)), tol)):
                                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', a)
                                C = _out_0
                                D = _out_1
                                R = _out_2
                                for col in ml.ml_iter(ml.ml_colon(1, ml.size(C, 2))):
                                    U = ml.ml_cell_set(U, ml.ml_mtimes(ml.ml_get(C, ml.ML_COLON, col), ml.ml_get(D, col, col)), jj, counter)
                                    V = ml.ml_cell_set(V, ml.ml_get(R, ml.ML_COLON, col), kk, counter)
                                    counter = ml.ml_add(counter, 1)
                        elif ml.ml_bool((ml.ml_bool(ml.isa(a, 'double')) and ml.ml_bool((ml.ml_bool(ml.isempty(a)) or ml.ml_bool(ml.ml_gt(ml.abs(a), tol)))))):
                            U = ml.ml_cell_set(U, a, jj, counter)
                            V = ml.ml_cell_set(V, 1, kk, counter)
                            counter = ml.ml_add(counter, 1)
                rk = ml.size(U, 2)
                S = ml.diag(ml.ones(rk, 1))
                na = ml.size(U, 1)
                nb = ml.size(V, 1)
            else:
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, ml.ml_transpose(A))
                U = _out_0
                S = _out_1
                V = _out_2
                rk = ml.find(ml.ml_gt(ml.diag(S), tol), 1, 'last')
                U = ml.ml_get(U, ml.ML_COLON, ml.ml_colon(1, rk))
                S = ml.ml_get(S, ml.ml_colon(1, rk), ml.ml_colon(1, rk))
                V = ml.ml_get(V, ml.ML_COLON, ml.ml_colon(1, rk))
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, ml.ml_transpose(A))
                na = _out_0
                nb = _out_1
        else:
            rk = ml.size(ml.ml_getfield(N, 'S'), 2)
            U = ml.ml_getfield(N, 'U')
            V = ml.ml_getfield(N, 'V')
            S = ml.ml_getfield(N, 'S')
            na = ml.size(U, 1)
            nb = ml.size(V, 1)
        CC = ml.cell(rk, 2)
        for jj in ml.ml_iter(ml.ml_colon(1, rk)):
            RIGHT = unconstrainedMatrixEquation(V, jj, n, xorder, ml.ml_get(rect, ml.ml_colon(1, 2)))
            LEFT = unconstrainedMatrixEquation(U, jj, m, yorder, ml.ml_get(rect, ml.ml_colon(3, 4)))
            singvalue = ml.sqrt(ml.ml_get(S, jj, jj))
            CC = ml.ml_cell_set(CC, ml.ml_mtimes(singvalue, RIGHT), jj, 2)
            CC = ml.ml_cell_set(CC, ml.ml_mtimes(singvalue, LEFT), jj, 1)
        ysplit = 0
        xsplit = 0
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.iscell(U))) and ml.ml_bool(ml.ml_not(ml.iscell(V))))):
            emask = ml.ml_colon(1, na, 2)
            omask = ml.ml_colon(2, na, 2)
            if ml.ml_bool(ml.ml_lt(ml.min(ml.norm(ml.ml_get(U, emask, ml.ML_COLON)), ml.norm(ml.ml_get(U, omask, ml.ML_COLON))), ml.ml_mtimes(10, tol))):
                ysplit = 1
            emask = ml.ml_colon(1, nb, 2)
            omask = ml.ml_colon(2, nb, 2)
            if ml.ml_bool(ml.ml_lt(ml.min(ml.norm(ml.ml_get(V, emask, ml.ML_COLON)), ml.norm(ml.ml_get(V, omask, ml.ML_COLON))), ml.ml_mtimes(10, tol))):
                xsplit = 1
        bcLeft = ml.ml_empty()
        leftVal = ml.ml_empty()
        bcRight = ml.ml_empty()
        rightVal = ml.ml_empty()
        bcUp = ml.ml_empty()
        upVal = ml.ml_empty()
        bcDown = ml.ml_empty()
        downVal = ml.ml_empty()
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'lbc')))):
            _out_0, _out_1 = ml.ml_call_nargout(2, chebop2.constructBC, ml.ml_getfield(N, 'lbc'), ml.ml_neg(1), m, n, ml.ml_get(rect, ml.ml_colon(3, 4)), ml.ml_get(rect, ml.ml_colon(1, 2)), xorder)
            bcLeft = _out_0
            leftVal = _out_1
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'rbc')))):
            _out_0, _out_1 = ml.ml_call_nargout(2, chebop2.constructBC, ml.ml_getfield(N, 'rbc'), 1, m, n, ml.ml_get(rect, ml.ml_colon(3, 4)), ml.ml_get(rect, ml.ml_colon(1, 2)), xorder)
            bcRight = _out_0
            rightVal = _out_1
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'ubc')))):
            _out_0, _out_1 = ml.ml_call_nargout(2, chebop2.constructBC, ml.ml_getfield(N, 'ubc'), 1, n, m, ml.ml_get(rect, ml.ml_colon(1, 2)), ml.ml_get(rect, ml.ml_colon(3, 4)), yorder)
            bcUp = _out_0
            upVal = _out_1
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'dbc')))):
            _out_0, _out_1 = ml.ml_call_nargout(2, chebop2.constructBC, ml.ml_getfield(N, 'dbc'), ml.ml_neg(1), n, m, ml.ml_get(rect, ml.ml_colon(1, 2)), ml.ml_get(rect, ml.ml_colon(3, 4)), yorder)
            bcDown = _out_0
            downVal = _out_1
        By = ml.ml_vertcat(ml.ml_transpose(bcUp), ml.ml_transpose(bcDown))
        Gy = ml.ml_vertcat(ml.ml_transpose(upVal), ml.ml_transpose(downVal))
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, canonicalBC, By, Gy)
        By = _out_0
        Gy = _out_1
        Py = _out_2
        Bx = ml.ml_vertcat(ml.ml_transpose(bcLeft), ml.ml_transpose(bcRight))
        Gx = ml.ml_vertcat(ml.ml_transpose(leftVal), ml.ml_transpose(rightVal))
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, canonicalBC, Bx, Gx)
        Bx = _out_0
        Gx = _out_1
        Px = _out_2
        Bx = ml.ml_transpose(Bx)
        Gx = ml.ml_transpose(Gx)
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'rhs')))) and ml.ml_bool((ml.ml_bool(ml.isa(ml.ml_getfield(N, 'rhs'), 'chebfun2')) or ml.ml_bool(ml.isa(ml.ml_getfield(N, 'rhs'), 'double')))))):
            f = ml.ml_add(f, ml.ml_getfield(N, 'rhs'))
        E = ml.zeros(m, n)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
        n2 = _out_0
        n1 = _out_1
        F = ml.ml_dispatch('chebcoeffs2', f)
        lmap = ultraS.convertmat(n1, 0, ml.ml_sub(yorder, 1))
        rmap = ultraS.convertmat(n2, 0, ml.ml_sub(xorder, 1))
        F = ml.ml_mtimes(ml.ml_mtimes(lmap, F), ml.ml_transpose(rmap))
        n1 = ml.min(n1, m)
        n2 = ml.min(n2, n)
        E = ml.ml_set_cow(E, ml.ml_get(F, ml.ml_colon(1, n1), ml.ml_colon(1, n2)), ml.ml_colon(1, n1), ml.ml_colon(1, n2))
        if ml.ml_bool(ml.ml_not(flag)):
            for jj in ml.ml_iter(ml.ml_colon(1, rk)):
                _out_0, _out_1 = ml.ml_call_nargout(2, zeroDOF, ml.ml_cell_get(CC, jj, 1), ml.ml_cell_get(CC, jj, 2), E, By, Gy)
                C = _out_0
                E = _out_1
                CC = ml.ml_cell_set(CC, C, jj, 1)
                _out_0, _out_1 = ml.ml_call_nargout(2, zeroDOF, ml.ml_cell_get(CC, jj, 2), ml.ml_cell_get(CC, jj, 1), ml.ml_transpose(E), ml.ml_transpose(Bx), ml.ml_transpose(Gx))
                C = _out_0
                E = _out_1
                CC = ml.ml_cell_set(CC, C, jj, 2)
                E = ml.ml_transpose(E)
            nn = ml.ml_sub(n, ml.max(xorder, yorder))
            mm = ml.ml_sub(m, ml.max(xorder, yorder))
            df1 = ml.max(0, ml.ml_sub(xorder, yorder))
            df2 = ml.max(0, ml.ml_sub(yorder, xorder))
            for jj in ml.ml_iter(ml.ml_colon(1, rk)):
                CC = ml.ml_cell_set(CC, ml.ml_get(ml.ml_cell_get(CC, jj, 1), ml.ml_colon(1, mm), ml.ml_colon(ml.ml_add(yorder, 1), ml.ml_sub(m, df1))), jj, 1)
                CC = ml.ml_cell_set(CC, ml.ml_get(ml.ml_cell_get(CC, jj, 2), ml.ml_colon(1, nn), ml.ml_colon(ml.ml_add(xorder, 1), ml.ml_sub(n, df2))), jj, 2)
            rhs = ml.ml_get(E, ml.ml_colon(1, mm), ml.ml_colon(1, nn))
        else:
            rhs = E
        bb = ml.ml_cell((bcLeft, bcRight, bcUp, bcDown))
        gg = ml.ml_cell((leftVal, rightVal, upVal, downVal))
        allbc = 0
        if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(bcUp))) and ml.ml_bool(ml.ml_not(ml.isempty(upVal))))) and ml.ml_bool(ml.ml_not(ml.isempty(bcRight))))) and ml.ml_bool(ml.ml_not(ml.isempty(rightVal))))):
            if ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(rightVal, ml.ml_colon(ml.ml_sub(ml.ml_end(rightVal, 0, 1), 4), ml.ml_end(rightVal, 0, 1))), ml.inf), ml.sqrt(tol))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(upVal, ml.ml_colon(ml.ml_sub(ml.ml_end(upVal, 0, 1), 4), ml.ml_end(upVal, 0, 1))), ml.inf), ml.sqrt(tol))))):
                allbc = ml.ml_add(allbc, ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_transpose(upVal), bcRight), ml.ml_mtimes(ml.ml_transpose(bcUp), rightVal))))
        if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(bcUp))) and ml.ml_bool(ml.ml_not(ml.isempty(upVal))))) and ml.ml_bool(ml.ml_not(ml.isempty(bcLeft))))) and ml.ml_bool(ml.ml_not(ml.isempty(leftVal))))):
            if ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(leftVal, ml.ml_colon(ml.ml_sub(ml.ml_end(leftVal, 0, 1), 4), ml.ml_end(leftVal, 0, 1))), ml.inf), ml.sqrt(tol))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(upVal, ml.ml_colon(ml.ml_sub(ml.ml_end(upVal, 0, 1), 4), ml.ml_end(upVal, 0, 1))), ml.inf), ml.sqrt(tol))))):
                allbc = ml.ml_add(allbc, ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_transpose(upVal), bcLeft), ml.ml_mtimes(ml.ml_transpose(bcUp), leftVal))))
        if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(bcDown))) and ml.ml_bool(ml.ml_not(ml.isempty(downVal))))) and ml.ml_bool(ml.ml_not(ml.isempty(bcRight))))) and ml.ml_bool(ml.ml_not(ml.isempty(rightVal))))):
            if ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(rightVal, ml.ml_colon(ml.ml_sub(ml.ml_end(rightVal, 0, 1), 4), ml.ml_end(rightVal, 0, 1))), ml.inf), ml.sqrt(tol))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(downVal, ml.ml_colon(ml.ml_sub(ml.ml_end(downVal, 0, 1), 4), ml.ml_end(downVal, 0, 1))), ml.inf), ml.sqrt(tol))))):
                allbc = ml.ml_add(allbc, ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_transpose(downVal), bcRight), ml.ml_mtimes(ml.ml_transpose(bcDown), rightVal))))
        if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(bcDown))) and ml.ml_bool(ml.ml_not(ml.isempty(downVal))))) and ml.ml_bool(ml.ml_not(ml.isempty(bcLeft))))) and ml.ml_bool(ml.ml_not(ml.isempty(leftVal))))):
            if ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(leftVal, ml.ml_colon(ml.ml_sub(ml.ml_end(leftVal, 0, 1), 4), ml.ml_end(leftVal, 0, 1))), ml.inf), ml.sqrt(tol))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(downVal, ml.ml_colon(ml.ml_sub(ml.ml_end(downVal, 0, 1), 4), ml.ml_end(downVal, 0, 1))), ml.inf), ml.sqrt(tol))))):
                allbc = ml.ml_add(allbc, ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_transpose(downVal), bcLeft), ml.ml_mtimes(ml.ml_transpose(bcDown), leftVal))))
        return ml.ml_return_n(_nargout, CC, rhs, bb, gg, Px, Py, xsplit, ysplit)

def unconstrainedMatrixEquation(ODE: Any = _UNSET, jj: Any = _UNSET, n: Any = _UNSET, order: Any = _UNSET, dom: Any = _UNSET) -> Any:
    B = ml.ml_empty()
    B = ml.spalloc(n, n, ml.ml_mtimes(3, n))
    for kk in ml.ml_iter(ml.ml_colon(1, ml.size(ODE, 1))):
        S = ultraS.convertmat(n, ml.ml_sub(kk, 1), ml.ml_sub(order, 1))
        D = ml.ml_mtimes(ml.ml_mpower(ml.ml_rdivide(2, ml.diff(dom)), ml.ml_sub(kk, 1)), ultraS.diffmat(n, ml.ml_sub(kk, 1)))
        if ml.ml_bool((ml.ml_bool(ml.iscell(ml.ml_get(ODE, kk, jj))) and ml.ml_bool(ml.isa(ml.ml_cell_get(ODE, kk, jj), 'chebfun')))):
            c = ml.ml_getfield(ml.ml_cell_get(ODE, kk, jj), 'coeffs')
            M = ultraS.multmat(n, c, ml.ml_sub(kk, 1))
            A = ml.ml_mtimes(ml.ml_mtimes(S, M), D)
        elif ml.ml_bool((ml.ml_bool(ml.iscell(ml.ml_get(ODE, kk, jj))) and ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_cell_get(ODE, kk, jj)))))):
            A = ml.ml_mtimes(ml.ml_times(ml.ml_cell_get(ODE, kk, jj), S), D)
        elif ml.ml_bool(ml.isa(ml.ml_get(ODE, kk, jj), 'double')):
            A = ml.ml_mtimes(ml.ml_times(ml.ml_get(ODE, kk, jj), S), D)
        else:
            A = ml.zeros(n)
        B = ml.ml_add(B, A)
    return B

def canonicalBC(B: Any = _UNSET, G: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        P = ml.ml_empty()
        P = nonsingularPermute(B)
        B = ml.ml_mtimes(B, P)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.lu, B)
        L = _out_0
        B = _out_1
        G = ml.ml_mldivide(L, G)
        if ml.ml_bool(ml.ml_gt(ml.min(ml.size(B)), 1)):
            D = ml.diag(ml.ml_rdivide(1, ml.diag(B)))
        elif ml.ml_bool(ml.ml_not(ml.isempty(B))):
            D = ml.ml_rdivide(1, ml.ml_get(B, 1, 1))
        else:
            D = ml.ml_empty()
        B = ml.ml_mtimes(D, B)
        G = ml.ml_mtimes(D, G)
        return ml.ml_return_n(_nargout, B, G, P)

def nonsingularPermute(B: Any = _UNSET) -> Any:
    P = ml.ml_empty()
    m = ml.size(B, 1)
    k = 1
    while ml.ml_bool(ml.ml_lt(ml.rank(ml.ml_get(B, ml.ML_COLON, ml.ml_colon(k, ml.ml_sub(ml.ml_add(m, k), 1)))), m)):
        k = ml.ml_add(k, 1)
        if ml.ml_bool(ml.ml_gt(ml.ml_add(m, k), ml.size(B, 2))):
            ml.error('CHEBFUN:CHEBOP2:discretize:nonsingularPermute:BCs', 'Boundary conditions are linearly dependent.')
    P = ml.speye(ml.size(B, 2))
    P = ml.ml_get(P, ml.ML_COLON, ml.ml_horzcat(ml.ml_colon(k, ml.ml_sub(ml.ml_add(m, k), 1)), ml.ml_colon(1, ml.ml_sub(k, 1)), ml.ml_colon(ml.ml_add(m, k), ml.ml_end(P, 1, 2))))
    return P

def zeroDOF(C1: Any = _UNSET, C2: Any = _UNSET, E: Any = _UNSET, B: Any = _UNSET, G: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if C1 is not _UNSET:
            C1 = ml.ml_copy(C1)
        if E is not _UNSET:
            E = ml.ml_copy(E)
        for ii in ml.ml_iter(ml.ml_colon(1, ml.size(B, 1))):
            for kk in ml.ml_iter(ml.ml_colon(1, ml.size(C1, 1))):
                if ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_get(C1, kk, ii)), ml.ml_mtimes(10, ml.eps))):
                    c = ml.ml_get(C1, kk, ii)
                    C1 = ml.ml_set_cow(C1, ml.ml_sub(ml.ml_get(C1, kk, ml.ML_COLON), ml.ml_mtimes(c, ml.ml_get(B, ii, ml.ML_COLON))), kk, ml.ML_COLON)
                    E = ml.ml_set_cow(E, ml.ml_sub(ml.ml_get(E, kk, ml.ML_COLON), ml.ml_mtimes(ml.ml_mtimes(c, ml.ml_get(G, ii, ml.ML_COLON)), ml.ml_transpose(C2))), kk, ml.ML_COLON)
        return ml.ml_return_n(_nargout, C1, E)
