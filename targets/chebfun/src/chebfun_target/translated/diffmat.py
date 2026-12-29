"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/diffmat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
barymat = LazySymbol('chebfun_target.translated.barymat', 'barymat')
chebcolloc1 = LazySymbol('chebfun_target.translated.chebcolloc1._class', 'chebcolloc1')
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
legpts = LazySymbol('chebfun_target.translated.legpts', 'legpts')
trigcolloc = LazySymbol('chebfun_target.translated.trigcolloc._class', 'trigcolloc')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diffmat(N: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    D = ml.ml_empty()
    BC = ml.ml_empty()
    _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6, _out_7, _out_8 = ml.ml_call_nargout(9, parseInputs, N, *(varargin[0] if varargin else ()))
    m = _out_0
    n = _out_1
    p = _out_2
    dom = _out_3
    bc = _out_4
    nlbc = _out_5
    nrbc = _out_6
    mapFrom = _out_7
    mapTo = _out_8
    if ml.ml_bool((ml.ml_bool(ml.strcmpi(mapFrom, mapTo)) and ml.ml_bool(ml.ml_eq(m, n)))):
        if ml.ml_bool(ml.strcmpi(mapFrom, 'chebkind1')):
            D = chebcolloc1.diffmat(n, p)
        elif ml.ml_bool(ml.strcmpi(mapFrom, 'chebkind2')):
            D = chebcolloc2.diffmat(n, p)
        elif ml.ml_bool(ml.strcmpi(mapFrom, 'periodic')):
            D = trigcolloc.diffmat(n, p)
        else:
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, legpts, n)
            x = _out_0
            ignored = _out_1
            v = _out_2
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpts, n)
            y = _out_0
            ignored = _out_1
            w = _out_2
            z = legpts(n)
            P1 = barymat(y, x, v)
            P2 = barymat(z, y, w)
            D = chebcolloc2.diffmat(n, p)
            D = ml.ml_mtimes(ml.ml_mtimes(P2, D), P1)
            d = ml.diag(ml.rot90(D))
            d = ml.ml_mrdivide(ml.ml_times(ml.sign(d), ml.ml_add(ml.abs(d), ml.abs(ml.flipud(d)))), 2)
            D = ml.ml_set_cow(D, d, ml.logical(ml.flipud(ml.eye(N))))
            DRot = ml.rot90(D, 2)
            idxTo = ml.rot90(ml.ml_not(ml.triu(ml.ones(N))))
            D = ml.ml_set_cow(D, ml.ml_mtimes(ml.ml_mpower(ml.ml_neg(1), p), ml.ml_get(DRot, idxTo)), idxTo)
            if ml.ml_bool(ml.ml_eq(ml.mod(N, 2), 1)):
                D = ml.ml_set_cow(D, 0, ml.ml_mrdivide(ml.ml_add(N, 1), 2), ml.ml_mrdivide(ml.ml_add(N, 1), 2))
    elif ml.ml_bool(ml.strcmpi(mapTo, 'chebkind1')):
        if ml.ml_bool(ml.strcmpi(mapFrom, 'chebkind1')):
            if ml.ml_bool(ml.ml_eq(p, 1)):
                D = rectdiff1(m, n)
            else:
                D = rectdiff_rec(m, n, p, 1)
        elif ml.ml_bool(ml.strcmpi(mapFrom, 'chebkind2')):
            if ml.ml_bool(ml.ml_eq(p, 1)):
                D = rectdiff2(m, n)
            else:
                D = rectdiff_rec(m, n, p, 2)
        else:
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, legpts, n)
            x = _out_0
            ignored = _out_1
            v = _out_2
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpts, n)
            y = _out_0
            ignored = _out_1
            w = _out_2
            z = chebpts(m, 1)
            P1 = barymat(y, x, v)
            P2 = barymat(z, y, w)
            D = chebcolloc2.diffmat(n, p)
            D = ml.ml_mtimes(ml.ml_mtimes(P2, D), P1)
    elif ml.ml_bool(ml.strcmpi(mapTo, 'chebkind2')):
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, chebpts, m)
        z = _out_0
        ignored = _out_1
        ignored = _out_2
        s = _out_3
        if ml.ml_bool(ml.strcmpi(mapFrom, 'chebkind1')):
            D = chebcolloc1.diffmat(n, p)
            _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, chebpts, n, 1)
            x = _out_0
            ignored = _out_1
            v = _out_2
            r = _out_3
            P = barymat(z, x, v, s, r, 1)
            D = ml.ml_mtimes(P, D)
        elif ml.ml_bool(ml.strcmpi(mapFrom, 'chebkind2')):
            D = chebcolloc2.diffmat(n, p)
            _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, chebpts, n)
            x = _out_0
            ignored = _out_1
            v = _out_2
            r = _out_3
            P = barymat(z, x, v, s, r, 1)
            D = ml.ml_mtimes(P, D)
        else:
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, legpts, n)
            x = _out_0
            ignored = _out_1
            v = _out_2
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpts, n)
            y = _out_0
            ignored = _out_1
            w = _out_2
            P1 = barymat(y, x, v)
            P2 = barymat(z, y, w)
            D = chebcolloc2.diffmat(n, p)
            D = ml.ml_mtimes(ml.ml_mtimes(P2, D), P1)
    elif ml.ml_bool(ml.strcmpi(mapTo, 'leg')):
        z = legpts(m)
        if ml.ml_bool(ml.strcmpi(mapFrom, 'chebkind1')):
            D = chebcolloc1.diffmat(n, p)
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpts, n, 1)
            x = _out_0
            ignored = _out_1
            v = _out_2
            P = barymat(z, x, v)
            D = ml.ml_mtimes(P, D)
        elif ml.ml_bool(ml.strcmpi(mapFrom, 'chebkind2')):
            D = chebcolloc2.diffmat(n, p)
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpts, n)
            x = _out_0
            ignored = _out_1
            v = _out_2
            P = barymat(z, x, v)
            D = ml.ml_mtimes(P, D)
        else:
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, legpts, n)
            x = _out_0
            ignored = _out_1
            v = _out_2
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpts, n)
            y = _out_0
            ignored = _out_1
            w = _out_2
            P1 = barymat(y, x, v)
            P2 = barymat(z, y, w)
            D = chebcolloc2.diffmat(n, p)
            D = ml.ml_mtimes(ml.ml_mtimes(P2, D), P1)
    scl = ml.ml_mpower(ml.ml_mrdivide(2, ml.ml_sub(ml.ml_get(dom, ml.ml_end(dom, 0, 1)), ml.ml_get(dom, 1))), p)
    D = ml.ml_mtimes(scl, D)
    if ml.ml_bool(ml.ml_not(ml.isempty(bc))):
        nbc = ml.ml_add(nlbc, nrbc)
        BC = ml.zeros(nbc, n)
        for j in ml.ml_iter(ml.ml_colon(1, nbc)):
            if ml.ml_bool(ml.ml_le(j, nlbc)):
                z = ml.ml_neg(1)
                r = ml.pi
                idx = 1
            else:
                z = 1
                r = 0
                idx = n
            _switch_val = ml.ml_cell_get(bc, j)
            if ml.ml_switch_match(_switch_val, 'dirichlet'):
                if ml.ml_bool(ml.strcmpi(mapFrom, 'chebkind1')):
                    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, chebpts, n, 1)
                    x = _out_0
                    ignored = _out_1
                    v = _out_2
                    t = _out_3
                    BC = ml.ml_set_cow(BC, barymat(z, x, v, r, t), j, ml.ML_COLON)
                elif ml.ml_bool(ml.strcmpi(mapFrom, 'chebkind2')):
                    I = ml.eye(n)
                    BC = ml.ml_set_cow(BC, ml.ml_get(I, idx, ml.ML_COLON), j, ml.ML_COLON)
                else:
                    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, legpts, n)
                    x = _out_0
                    ignored = _out_1
                    v = _out_2
                    BC = ml.ml_set_cow(BC, barymat(z, x, v), j, ml.ML_COLON)
            elif ml.ml_switch_match(_switch_val, 'neumann'):
                if ml.ml_bool(ml.strcmpi(mapFrom, 'chebkind1')):
                    DD = diffmat(n, 1, dom, 'chebkind1')
                    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, chebpts, n, 1)
                    x = _out_0
                    ignored = _out_1
                    v = _out_2
                    t = _out_3
                    P = barymat(z, x, v, r, t)
                    DD = ml.ml_mtimes(P, DD)
                    BC = ml.ml_set_cow(BC, DD, j, ml.ML_COLON)
                elif ml.ml_bool(ml.strcmpi(mapFrom, 'chebkind2')):
                    DD = diffmat(n, 1, dom)
                    BC = ml.ml_set_cow(BC, ml.ml_get(DD, idx, ml.ML_COLON), j, ml.ML_COLON)
                else:
                    DD = diffmat(n, 1, dom)
                    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, legpts, n)
                    x = _out_0
                    ignored = _out_1
                    v = _out_2
                    y = chebpts(n)
                    P = barymat(y, x, v)
                    DD = ml.ml_mtimes(DD, P)
                    BC = ml.ml_set_cow(BC, ml.ml_get(DD, idx, ml.ML_COLON), j, ml.ML_COLON)
            elif ml.ml_switch_match(_switch_val, 'sum'):
                if ml.ml_bool(ml.strcmpi(mapFrom, 'chebkind1')):
                    _out_0, _out_1 = ml.ml_call_nargout(2, chebpts, n, dom, 1)
                    ignored = _out_0
                    w = _out_1
                elif ml.ml_bool(ml.strcmpi(mapFrom, 'chebkind2')):
                    _out_0, _out_1 = ml.ml_call_nargout(2, chebpts, n, dom)
                    ignored = _out_0
                    w = _out_1
                else:
                    _out_0, _out_1 = ml.ml_call_nargout(2, legpts, n, dom)
                    ignored = _out_0
                    w = _out_1
                BC = ml.ml_set_cow(BC, w, j, ml.ML_COLON)
            else:
                ml.error('CHEBFUN:diffmat:wrongBC', 'Unknown type of boundary conditions.')
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(bc))) and ml.ml_bool(ml.ml_eq(m, n)))):
        D = ml.ml_set_cow(D, ml.ml_get(BC, ml.ml_colon(1, nlbc), ml.ML_COLON), ml.ml_colon(1, nlbc), ml.ML_COLON)
        D = ml.ml_set_cow(D, ml.ml_get(BC, ml.ml_colon(ml.ml_add(nlbc, 1), ml.ml_end(BC, 0, 2)), ml.ML_COLON), ml.ml_colon(ml.ml_add(ml.ml_sub(ml.ml_end(D, 0, 2), nrbc), 1), ml.ml_end(D, 0, 2)), ml.ML_COLON)
    elif ml.ml_bool(ml.ml_not(ml.isempty(bc))):
        D = ml.ml_vertcat(ml.ml_get(BC, ml.ml_colon(1, nlbc), ml.ML_COLON), D, ml.ml_get(BC, ml.ml_colon(ml.ml_add(nlbc, 1), ml.ml_end(BC, 0, 2)), ml.ML_COLON))
    return D

def rectdiff1(m: Any = _UNSET, n: Any = _UNSET) -> Any:
    D = ml.ml_empty()
    sgn = ml.ml_empty()
    T = ml.ml_transpose(chebtech1.angles(n))
    c = ml.ml_sub(n, m)
    TAU = chebtech1.angles(m)
    denom = ml.bsxfun((lambda u, v: ml.ml_times(ml.ml_mtimes(2, ml.sin(ml.ml_mrdivide(ml.ml_add(v, u), 2))), ml.sin(ml.ml_mrdivide(ml.ml_sub(v, u), 2)))), T, TAU)
    sgn = ml.ones(m, n)
    if ml.ml_bool(ml.mod(c, 2)):
        sgn = ml.ml_set_cow(sgn, ml.ml_neg(1), ml.ml_colon(1, ml.ml_end(sgn, 0, 2), 2), ml.ml_colon(2, ml.ml_end(sgn, 1, 2), 2))
        sgn = ml.ml_set_cow(sgn, ml.ml_neg(1), ml.ml_colon(2, ml.ml_end(sgn, 0, 2), 2), ml.ml_colon(1, ml.ml_end(sgn, 1, 2), 2))
    else:
        sgn = ml.ml_set_cow(sgn, ml.ml_neg(1), ml.ml_colon(1, ml.ml_end(sgn, 0, 2), 2), ml.ml_colon(1, ml.ml_end(sgn, 1, 2), 2))
        sgn = ml.ml_set_cow(sgn, ml.ml_neg(1), ml.ml_colon(2, ml.ml_end(sgn, 0, 2), 2), ml.ml_colon(2, ml.ml_end(sgn, 1, 2), 2))
    D = ml.ml_rdivide(ml.ml_times(sgn, ml.ml_sub(ml.ml_mtimes(ml.ml_rdivide(ml.cos(ml.ml_mtimes(c, TAU)), ml.sin(TAU)), ml.sin(T)), ml.ml_rdivide(ml.ml_mtimes(ml.ml_mrdivide(ml.sin(ml.ml_mtimes(c, TAU)), n), ml.sin(T)), denom))), denom)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, ml.abs(denom), ml.ml_empty(), 2)
    idx = _out_1
    idx = ml.sub2ind(ml.ml_horzcat(m, n), ml.ml_colon(1, m), ml.ml_transpose(idx))
    D = ml.ml_set_cow(D, 0, idx)
    D = ml.ml_set_cow(D, ml.ml_neg(ml.sum(D, 2)), idx)
    if ml.ml_bool(ml.ml_eq(c, 1)):
        ii = ml.logical(ml.rot90(ml.tril(ml.ones(m, n)), 2))
        rot90D = ml.rot90(D, 2)
        D = ml.ml_set_cow(D, ml.ml_neg(ml.ml_get(rot90D, ii)), ii)
    return D

def rectdiff2(m: Any = _UNSET, n: Any = _UNSET) -> Any:
    D = ml.ml_empty()
    nm1 = ml.ml_sub(n, 1)
    cm1 = ml.ml_sub(nm1, m)
    t = ml.ml_transpose(chebpts(n))
    tau = chebpts(m, 1)
    T = ml.ml_transpose(chebtech2.angles(n))
    TAU = chebtech1.angles(m)
    denom = ml.ml_mtimes(2, ml.bsxfun((lambda u, v: ml.ml_times(ml.sin(ml.ml_mrdivide(ml.ml_add(v, u), 2)), ml.sin(ml.ml_mrdivide(ml.ml_sub(v, u), 2)))), T, TAU))
    numer = ml.bsxfun(ml.ml_times, ml.ml_sub(1, ml.ml_mtimes(tau, t)), ml.ml_rdivide(ml.cos(ml.ml_mtimes(cm1, TAU)), ml.sin(TAU)))
    sgn = ml.ml_mpower(ml.ml_neg(1), cm1)
    if ml.ml_bool(ml.ml_eq(cm1, 0)):
        D = ml.ml_mrdivide(ml.ml_rdivide(numer, ml.ml_power(denom, 2)), nm1)
    else:
        D = ml.ml_add(ml.ml_rdivide(ml.repmat(ml.sin(ml.ml_mtimes(cm1, TAU)), 1, n), denom), ml.ml_mrdivide(ml.ml_rdivide(numer, ml.ml_power(denom, 2)), nm1))
        D = ml.ml_mtimes(sgn, D)
    D = ml.ml_set_cow(D, ml.ml_mtimes(0.5, ml.ml_get(D, ml.ML_COLON, ml.ml_horzcat(1, n))), ml.ML_COLON, ml.ml_horzcat(1, n))
    if ml.ml_bool(ml.ml_eq(cm1, 0)):
        ii = ml.logical(ml.rot90(ml.tril(ml.ones(m, n)), 2))
        rot90D = ml.rot90(D, 2)
        D = ml.ml_set_cow(D, ml.ml_mtimes(sgn, ml.ml_get(rot90D, ii)), ii)
    D = ml.ml_set_cow(D, ml.ml_neg(ml.ml_get(D, ml.ml_colon(1, ml.ml_end(D, 0, 2), 2), ml.ml_colon(1, ml.ml_end(D, 1, 2), 2))), ml.ml_colon(1, ml.ml_end(D, 0, 2), 2), ml.ml_colon(1, ml.ml_end(D, 1, 2), 2))
    D = ml.ml_set_cow(D, ml.ml_neg(ml.ml_get(D, ml.ml_colon(2, ml.ml_end(D, 0, 2), 2), ml.ml_colon(2, ml.ml_end(D, 1, 2), 2))), ml.ml_colon(2, ml.ml_end(D, 0, 2), 2), ml.ml_colon(2, ml.ml_end(D, 1, 2), 2))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, ml.abs(denom), ml.ml_empty(), 2)
    idx = _out_1
    idx = ml.sub2ind(ml.ml_horzcat(m, n), ml.ml_colon(1, m), ml.ml_transpose(idx))
    D = ml.ml_set_cow(D, 0, idx)
    D = ml.ml_set_cow(D, ml.ml_neg(ml.sum(D, 2)), idx)
    if ml.ml_bool(ml.ml_eq(cm1, 0)):
        D = ml.ml_set_cow(D, ml.ml_mrdivide(ml.ml_neg(0.25), ml.ml_mtimes(ml.ml_mtimes(nm1, ml.sin(ml.ml_mrdivide(ml.pi, ml.ml_mtimes(2, m)))), ml.ml_mpower(ml.sin(ml.ml_mrdivide(ml.pi, ml.ml_mtimes(4, m))), 2))), 1)
        D = ml.ml_set_cow(D, ml.ml_neg(ml.ml_get(D, 1)), ml.ml_end(D, 0, 1))
        D = ml.ml_set_cow(D, ml.ml_neg(ml.sum(ml.ml_get(D, 1, ml.ml_horzcat(1, ml.ml_colon(3, ml.ml_end(D, 1, 2)))))), 1, 2)
        D = ml.ml_set_cow(D, ml.ml_neg(ml.ml_get(D, 1, 2)), ml.ml_end(D, 0, 2), ml.ml_sub(ml.ml_end(D, 1, 2), 1))
    return D

def rectdiff_rec(m: Any = _UNSET, n: Any = _UNSET, p: Any = _UNSET, kind: Any = _UNSET) -> Any:
    D = ml.ml_empty()
    sgn = ml.ml_empty()
    sgn = ml.ones(1, n)
    sgn = ml.ml_set_cow(sgn, ml.ml_neg(1), ml.ml_colon(1, ml.ml_end(sgn, 0, 1), 2))
    if ml.ml_bool(ml.ml_eq(kind, 1)):
        T = ml.ml_transpose(chebtech1.angles(n))
        D = rectdiff1(m, n)
        a = ml.ml_vertcat(ml.zeros(n, 1), 1)
        sgn = ml.ml_mrdivide(ml.ml_times(ml.ml_mtimes(ml.ml_mpower(ml.ml_neg(1), ml.ml_sub(n, 1)), sgn), ml.sin(T)), n)
    else:
        T = ml.ml_transpose(chebtech2.angles(n))
        D = rectdiff2(m, n)
        a = ml.ml_vertcat(ml.zeros(ml.ml_sub(n, 2), 1), ml.ml_neg(1), 0, 1)
        sgn = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mpower(ml.ml_neg(1), ml.ml_sub(n, 1)), sgn), ml.ml_mtimes(2, ml.ml_sub(n, 1)))
        sgn = ml.ml_set_cow(sgn, ml.ml_mrdivide(ml.ml_get(sgn, ml.ml_horzcat(1, n)), 2), ml.ml_horzcat(1, n))
    tau = chebpts(m, 1)
    TAU = chebtech1.angles(m)
    a = computeDerCoeffs(a)
    denom = ml.bsxfun((lambda u, v: ml.ml_times(ml.ml_mtimes(2, ml.sin(ml.ml_mrdivide(ml.ml_add(v, u), 2))), ml.sin(ml.ml_mrdivide(ml.ml_sub(v, u), 2)))), T, TAU)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, ml.abs(denom), ml.ml_empty(), 2)
    idx = _out_1
    idx = ml.sub2ind(ml.ml_horzcat(m, n), ml.ml_colon(1, m), ml.ml_transpose(idx))
    for l in ml.ml_iter(ml.ml_colon(2, p)):
        a = computeDerCoeffs(a)
        Tt = chebtech.clenshaw(tau, a)
        D = ml.ml_rdivide(ml.ml_add(ml.ml_mtimes(Tt, sgn), ml.ml_mtimes(l, D)), denom)
    D = ml.ml_set_cow(D, 0, idx)
    D = ml.ml_set_cow(D, ml.ml_neg(ml.sum(D, 2)), idx)
    return D

def computeDerCoeffs(c: Any = _UNSET) -> Any:
    cout = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, c)
    n = _out_0
    m = _out_1
    cout = ml.zeros(ml.ml_sub(n, 1), m)
    w = ml.repmat(ml.ml_mtimes(2, ml.ml_ctranspose(ml.ml_colon(1, ml.ml_sub(n, 1)))), 1, m)
    v = ml.ml_times(w, ml.ml_get(c, ml.ml_colon(2, ml.ml_end(c, 0, 2)), ml.ML_COLON))
    cout = ml.ml_set_cow(cout, ml.cumsum(ml.ml_get(v, ml.ml_colon(ml.ml_sub(n, 1), 1, ml.ml_neg(2)), ml.ML_COLON)), ml.ml_colon(ml.ml_sub(n, 1), 1, ml.ml_neg(2)), ml.ML_COLON)
    cout = ml.ml_set_cow(cout, ml.cumsum(ml.ml_get(v, ml.ml_colon(ml.ml_sub(n, 2), 1, ml.ml_neg(2)), ml.ML_COLON)), ml.ml_colon(ml.ml_sub(n, 2), 1, ml.ml_neg(2)), ml.ML_COLON)
    cout = ml.ml_set_cow(cout, ml.ml_mtimes(0.5, ml.ml_get(cout, 1, ml.ML_COLON)), 1, ml.ML_COLON)
    return cout

def parseInputs(N: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        m = ml.ml_empty()
        n = ml.ml_empty()
        p = ml.ml_empty()
        dom = ml.ml_empty()
        bc = ml.ml_empty()
        nlbc = ml.ml_empty()
        nrbc = ml.ml_empty()
        mapFrom = ml.ml_empty()
        mapTo = ml.ml_empty()
        p = 1
        dom = ml.ml_horzcat(ml.ml_neg(1), 1)
        mapFrom = ml.ml_empty()
        mapTo = ml.ml_empty()
        lbc = ml.ml_cell()
        nlbc = 0
        rbc = ml.ml_cell()
        nrbc = 0
        isLbcGiven = 0
        isRbcGiven = 0
        if ml.ml_bool(ml.isscalar(N)):
            n = N
            m = n
        elif ml.ml_bool(ml.ml_lt(ml.ml_get(N, 2), 0)):
            n = ml.ml_get(N, 1)
            m = ml.ml_add(n, ml.ml_get(N, 2))
        else:
            m = ml.ml_get(N, 1)
            n = ml.ml_get(N, 2)
        for j in ml.ml_iter(ml.ml_colon(1, ml.numel(varargin))):
            v = ml.ml_cell_get(varargin, j)
            if ml.ml_bool(ml.isnumeric(v)):
                if ml.ml_bool(ml.isempty(v)):
                    if ml.ml_bool(ml.ml_not(isLbcGiven)):
                        lbc = ml.ml_cell()
                        isLbcGiven = 1
                    elif ml.ml_bool(ml.ml_not(isRbcGiven)):
                        rbc = ml.ml_cell()
                        isRbcGiven = 1
                elif ml.ml_bool(ml.isscalar(v)):
                    p = v
                else:
                    dom = v
            elif ml.ml_bool(ml.ischar(v)):
                _switch_val = v
                if ml.ml_switch_match(_switch_val, 'rect'):
                    if ml.ml_bool(ml.strcmpi(mapFrom, 'periodic')):
                        ml.error('CHEBFUN:diffmat:wrongInput', ml.ml_horzcat('Rectangular Fourier differentiation matrices are ', 'not supported.'))
                    if ml.ml_bool(ml.isscalar(N)):
                        m = ml.ml_sub(n, p)
                elif ml.ml_bool(ml.ml_eq(_switch_val, 'periodic')) or ml.ml_bool(ml.ml_eq(_switch_val, 'trig')):
                    mapFrom = 'periodic'
                    mapTo = 'periodic'
                    if ml.ml_bool(ml.ml_ne(m, n)):
                        ml.error('CHEBFUN:diffmat:wrongInput', ml.ml_horzcat('Rectangular Fourier differentiation matrices are ', 'not supported.'))
                elif ml.ml_bool(ml.ml_eq(_switch_val, 'chebkind1')) or ml.ml_bool(ml.ml_eq(_switch_val, 'chebkind2')) or ml.ml_bool(ml.ml_eq(_switch_val, 'leg')):
                    if ml.ml_bool(ml.isempty(mapFrom)):
                        mapFrom = v
                    elif ml.ml_bool(ml.isempty(mapTo)):
                        mapTo = v
                    else:
                        ml.error('CHEBFUN:diffmat:unknown', 'Too many inputs for grid type.')
                elif ml.ml_bool(ml.ml_eq(_switch_val, 'dirichlet')) or ml.ml_bool(ml.ml_eq(_switch_val, 'neumann')) or ml.ml_bool(ml.ml_eq(_switch_val, 'sum')) or ml.ml_bool(ml.ml_eq(_switch_val, ml.ml_empty())):
                    if ml.ml_bool(ml.ml_not(isLbcGiven)):
                        lbc = ml.ml_cell((v,))
                        isLbcGiven = 1
                    elif ml.ml_bool(ml.ml_not(isRbcGiven)):
                        rbc = ml.ml_cell((v,))
                        isRbcGiven = 1
                    else:
                        ml.error('CHEBFUN:diffmat:unknown', ml.ml_horzcat('Too many inputs for boundary condition. ', 'Use curly brackets to group left and right ', 'boundary conditions, if multiple boundary ', 'conditions are considered at one boundary.'))
                else:
                    ml.error('CHEBFUN:diffmat:unknown', ml.ml_horzcat('Unknown input ', v))
            elif ml.ml_bool(ml.iscell(v)):
                if ml.ml_bool(ml.ml_not(isLbcGiven)):
                    lbc = v
                    isLbcGiven = 1
                elif ml.ml_bool(ml.ml_not(isRbcGiven)):
                    rbc = v
                    isRbcGiven = 1
                else:
                    ml.error('CHEBFUN:diffmat:unknown', 'Unrecognized boundary condition.')
            else:
                ml.error('CHEBFUN:diffmat:unknown', 'Unknown input of type %s.', ml.class_(v))
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(mapFrom))) and ml.ml_bool(ml.isempty(mapTo)))):
            mapTo = mapFrom
        if ml.ml_bool(ml.isempty(mapFrom)):
            mapFrom = 'chebkind2'
            mapTo = 'chebkind2'
        if ml.ml_bool(ml.ml_lt(p, 0)):
            ml.error('CHEBFUN:diffmat:wrongInput', 'The order of differentiation matrix must be non-negative.')
        if ml.ml_bool(ml.ml_gt(ml.numel(dom), 2)):
            dom = ml.ml_get(dom, ml.ml_horzcat(1, ml.ml_end(dom, 0, 1)))
            ml.warning('CHEBFUN:diffmat:noBreaks', 'DIFFMAT does not support domains with breakpoints.')
        bc = ml.ml_horzcat(lbc, rbc)
        if ml.ml_bool(ml.ml_not(ml.isempty(bc))):
            if ml.ml_bool(ml.isa(mapTo, 'periodic')):
                ml.error('CHEBFUN:diffmat:wrongBC', ml.ml_horzcat('For periodic functions, there is no need to specify boundary ', 'conditions.'))
            nlbc = ml.numel(lbc)
            nrbc = ml.numel(rbc)
            nbc = ml.ml_add(nlbc, nrbc)
            if ml.ml_bool(ml.ml_ne(nbc, p)):
                ml.error('CHEBFUN:diffmat:wrongBC', ml.ml_horzcat('The number of boundary conditions must match differentiation ', 'order p.'))
        return ml.ml_return_n(_nargout, m, n, p, dom, bc, nlbc, nrbc, mapFrom, mapTo)
