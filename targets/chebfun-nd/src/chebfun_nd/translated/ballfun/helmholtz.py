"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/helmholtz.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')
chebvals2legcoeffs = LazySymbol('chebfun_target.translated.chebvals2legcoeffs', 'chebvals2legcoeffs')
legcoeffs2chebvals = LazySymbol('chebfun_target.translated.legcoeffs2chebvals', 'legcoeffs2chebvals')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')
trigspec = LazySymbol('chebfun_target.translated.trigspec._class', 'trigspec')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def helmholtz(f: Any = _UNSET, K: Any = _UNSET, BC: Any = _UNSET, m: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f, K, BC, m) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    u = ml.ml_empty()
    CFS = ml.ml_empty()
    XLeg = ml.ml_empty()
    Xchebvals = ml.ml_empty()
    ff = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        u = f
        return u
    isNeumann = ml.any(ml.find(ml.cellfun(ml.ml_anon((lambda p: ml.strcmp(p, 'neumann')), "@(p)strcmp(p,'neumann')"), varargin)))
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 4)) and ml.ml_bool(ml.isnumeric(ml.ml_cell_get(varargin, 1))))):
        n = ml.ml_cell_get(varargin, 1)
    else:
        n = m
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 5)) and ml.ml_bool(ml.isnumeric(ml.ml_cell_get(varargin, 2))))):
        p = ml.ml_cell_get(varargin, 2)
    else:
        p = m
    if ml.ml_bool(isNeumann):
        m = ml.ml_sub(ml.ml_add(m, 1), ml.mod(m, 2))
    F = ml.ml_dispatch('coeffs3', f, m, n, p)
    ord = ml.ml_horzcat(1, 3, 2)
    F = ml.permute(F, ord)
    DC2 = ultraS.diffmat(m, 2)
    S12 = ultraS.convertmat(m, 1, 1)
    Mr = ultraS.multmat(m, ml.ml_vertcat(0, 1), 1)
    Mr2 = ultraS.multmat(m, ml.ml_vertcat(0.5, 0, 0.5), 2)
    DC1 = ultraS.diffmat(m, 1)
    Msin2 = trigspec.multmat(p, ml.ml_vertcat(ml.ml_neg(0.25), 0, 0.5, 0, ml.ml_neg(0.25)))
    I = ml.speye(p)
    S02 = ultraS.convertmat(m, 0, 1)
    DF2 = trigspec.diffmat(p, 2)
    Mcossin = trigspec.multmat(p, ml.ml_vertcat(0.25j, 0, 0, 0, ml.ml_neg(0.25j)))
    DF1 = trigspec.diffmat(p, 1)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ComputeBoundary, BC, m, n, p, isNeumann)
    BC1 = _out_0
    BC2 = _out_1
    bc = _out_2
    CFS = ml.zeros(m, p, n)
    if ml.ml_bool(ml.ml_gt(ml.abs(K), 1)):
        Lr = ml.ml_add(ml.ml_add(ml.ml_mrdivide(ml.ml_mtimes(Mr2, DC2), ml.ml_mpower(K, 2)), ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, S12), Mr), DC1), ml.ml_mpower(K, 2))), ml.ml_mtimes(Mr2, S02))
    else:
        Lr = ml.ml_add(ml.ml_add(ml.ml_mtimes(Mr2, DC2), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, S12), Mr), DC1)), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mpower(K, 2), Mr2), S02))
    Lth = ml.ml_add(ml.ml_mtimes(Msin2, DF2), ml.ml_mtimes(Mcossin, DF1))
    D = ml.ml_get(bc, ml.ML_COLON, ml.ml_colon(2, 3))
    bc = ml.ml_mldivide(ml.ml_get(bc, ml.ML_COLON, ml.ml_colon(2, 3)), bc)
    myS02 = S02
    c1 = ml.ml_get(myS02, ml.ML_COLON, ml.ml_colon(2, 3))
    c2 = ml.ml_get(Lr, ml.ML_COLON, ml.ml_colon(2, 3))
    myS02 = ml.ml_sub(myS02, ml.ml_mtimes(ml.ml_get(myS02, ml.ML_COLON, ml.ml_colon(2, 3)), bc))
    Lr = ml.ml_sub(Lr, ml.ml_mtimes(ml.ml_get(Lr, ml.ML_COLON, ml.ml_colon(2, 3)), bc))
    ListFourierMode = ml.ml_empty()
    for k in ml.ml_iter(ml.ml_colon(1, n)):
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_get(F, ml.ML_COLON, ml.ML_COLON, k), ml.inf), 1e-16)) or ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_get(BC1, k, ml.ML_COLON), ml.inf), 1e-16)))) or ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_get(BC2, k, ml.ML_COLON), ml.inf), 1e-16)))):
            ListFourierMode = ml.ml_horzcat(ListFourierMode, k)
    shift = ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1)
    for k in ml.ml_iter(ListFourierMode):
        BC = ml.ml_mldivide(D, ml.ml_vertcat(ml.ml_get(BC1, k, ml.ML_COLON), ml.ml_get(BC2, k, ml.ML_COLON)))
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(k, ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1))) and ml.ml_bool(ml.ml_eq(K, 0)))) and ml.ml_bool(isNeumann))):
            ff = ml.ml_mtimes(ml.ml_mtimes(Mr2, S02), ml.ml_get(F, ml.ML_COLON, ml.ML_COLON, k))
            p_tilde = ml.max(ml.ml_sub(ml.ml_mtimes(2, p), 2), 1)
            Xchebvals = ml.zeros(p_tilde, m)
            Xchebvals = ml.ml_set_cow(Xchebvals, ml.ml_transpose(ff), ml.ml_colon(ml.ml_sub(ml.ml_add(ml.floor(ml.ml_mrdivide(p_tilde, 2)), 1), ml.floor(ml.ml_mrdivide(p, 2))), ml.ml_sub(ml.ml_add(ml.floor(ml.ml_mrdivide(p_tilde, 2)), p), ml.floor(ml.ml_mrdivide(p, 2)))), ml.ML_COLON)
            Xchebvals = trigtech.coeffs2vals(Xchebvals)
            ff = chebvals2legcoeffs(ml.ml_get(Xchebvals, ml.ml_colon(1, p), ml.ML_COLON))
            Xchebvals = ml.zeros(p_tilde, 2)
            Xchebvals = ml.ml_set_cow(Xchebvals, ml.ml_transpose(BC), ml.ml_colon(ml.ml_sub(ml.ml_add(ml.floor(ml.ml_mrdivide(p_tilde, 2)), 1), ml.floor(ml.ml_mrdivide(p, 2))), ml.ml_sub(ml.ml_add(ml.floor(ml.ml_mrdivide(p_tilde, 2)), p), ml.floor(ml.ml_mrdivide(p, 2)))), ml.ML_COLON)
            Xchebvals = trigtech.coeffs2vals(Xchebvals)
            BCLeg = chebvals2legcoeffs(ml.ml_get(Xchebvals, ml.ml_colon(1, p), ml.ML_COLON))
            XLeg = ml.zeros(p, m)
            for j in ml.ml_iter(ml.ml_colon(1, p)):
                A = ml.ml_sub(Lr, ml.ml_mtimes(ml.ml_mtimes(j, ml.ml_sub(j, 1)), myS02))
                c3 = ml.ml_sub(c2, ml.ml_mtimes(ml.ml_mtimes(j, ml.ml_sub(j, 1)), c1))
                ff = ml.ml_set_cow(ff, ml.ml_sub(ml.ml_get(ff, j, ml.ML_COLON), ml.ml_mtimes(ml.ml_get(BCLeg, j, ml.ML_COLON), ml.ml_transpose(c3))), j, ml.ML_COLON)
                if ml.ml_bool(ml.ml_gt(j, 1)):
                    X = ml.ml_mldivide(ml.ml_get(A, ml.ml_colon(1, ml.ml_sub(ml.ml_end(A, 0, 2), 2)), ml.ml_horzcat(1, ml.ml_colon(4, ml.ml_end(A, 1, 2)))), ml.ml_transpose(ml.ml_get(ff, j, ml.ml_colon(1, ml.ml_sub(ml.ml_end(ff, 1, 2), 2)))))
                    X = ml.ml_transpose(X)
                else:
                    X = ml.ml_mldivide(ml.ml_get(A, ml.ml_colon(1, ml.ml_sub(ml.ml_end(A, 0, 2), 3)), ml.ml_colon(4, ml.ml_end(A, 1, 2))), ml.ml_transpose(ml.ml_get(ff, j, ml.ml_colon(1, ml.ml_sub(ml.ml_end(ff, 1, 2), 3)))))
                    X = ml.ml_horzcat(0, ml.ml_transpose(X))
                col = ml.ml_sub(ml.ml_get(BCLeg, j, ml.ML_COLON), ml.ml_mtimes(X, ml.ml_transpose(ml.ml_get(bc, ml.ML_COLON, ml.ml_horzcat(1, ml.ml_colon(4, ml.ml_end(bc, 1, 2)))))))
                XLeg = ml.ml_set_cow(XLeg, ml.ml_horzcat(ml.ml_get(X, 1), col, ml.ml_get(X, ml.ml_colon(2, ml.ml_end(X, 0, 1)))), j, ml.ML_COLON)
            Xchebvals = legcoeffs2chebvals(XLeg)
            Xfourier = trigtech.vals2coeffs(ml.ml_vertcat(Xchebvals, ml.flipud(ml.ml_get(Xchebvals, ml.ml_colon(2, ml.ml_sub(ml.ml_end(Xchebvals, 0, 2), 1)), ml.ML_COLON))))
            CFS = ml.ml_set_cow(CFS, ml.ml_transpose(ml.ml_get(Xfourier, ml.ml_colon(ml.ml_sub(ml.ml_add(ml.floor(ml.ml_mrdivide(p_tilde, 2)), 1), ml.floor(ml.ml_mrdivide(p, 2))), ml.ml_sub(ml.ml_add(ml.floor(ml.ml_mrdivide(p_tilde, 2)), p), ml.floor(ml.ml_mrdivide(p, 2)))), ml.ML_COLON)), ml.ML_COLON, ml.ML_COLON, k)
        else:
            A = ml.ml_sub(Lth, ml.ml_mtimes(ml.ml_mpower(ml.ml_sub(k, shift), 2), I))
            ff = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(Mr2, S02), ml.ml_get(F, ml.ML_COLON, ml.ML_COLON, k)), ml.ml_transpose(Msin2))
            if ml.ml_bool(ml.ml_gt(ml.abs(K), 1)):
                A = ml.ml_mrdivide(A, ml.ml_mpower(K, 2))
                ff = ml.ml_mrdivide(ff, ml.ml_mpower(K, 2))
            ff = ml.ml_sub(ml.ml_sub(ff, ml.ml_mtimes(ml.ml_mtimes(c1, BC), ml.ml_transpose(A))), ml.ml_mtimes(ml.ml_mtimes(c2, BC), ml.ml_transpose(Msin2)))
            X = chebop2.bartelsStewart(ml.ml_get(Lr, ml.ml_colon(1, ml.ml_sub(ml.ml_end(Lr, 0, 2), 2)), ml.ml_horzcat(1, ml.ml_colon(4, ml.ml_end(Lr, 1, 2)))), Msin2, ml.ml_get(myS02, ml.ml_colon(1, ml.ml_sub(ml.ml_end(myS02, 0, 2), 2)), ml.ml_horzcat(1, ml.ml_colon(4, ml.ml_end(myS02, 1, 2)))), A, ml.ml_get(ff, ml.ml_colon(1, ml.ml_sub(ml.ml_end(ff, 0, 2), 2)), ml.ML_COLON), 0, 0)
            col = ml.ml_sub(BC, ml.ml_mtimes(ml.ml_get(bc, ml.ML_COLON, ml.ml_horzcat(1, ml.ml_colon(4, ml.ml_end(bc, 1, 2)))), X))
            CFS = ml.ml_set_cow(CFS, ml.ml_vertcat(ml.ml_get(X, 1, ml.ML_COLON), col, ml.ml_get(X, ml.ml_colon(2, ml.ml_end(X, 0, 2)), ml.ML_COLON)), ml.ML_COLON, ml.ML_COLON, k)
    ord = ml.ml_horzcat(1, 3, 2)
    CFS = ml.permute(CFS, ord)
    u = ballfun(CFS, 'coeffs')
    return u

def ComputeBoundary(BC: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, p: Any = _UNSET, isNeumann: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        BC1 = ml.ml_empty()
        BC2 = ml.ml_empty()
        bc = ml.ml_empty()
        if ml.ml_bool(ml.isa(BC, 'function_handle')):
            if ml.ml_bool(ml.ml_eq(ml.nargin(BC), 3)):
                BC_polar = (lambda BC=BC: ml.ml_anon((lambda lam, th: ml.ml_get(BC, ml.ml_times(ml.cos(lam), ml.sin(th)), ml.ml_times(ml.sin(lam), ml.sin(th)), ml.cos(th))), '@(lam,th)BC(cos(lam).*sin(th),sin(lam).*sin(th),cos(th))'))()
                BC = BC_polar
            th = ml.ml_mtimes(ml.pi, trigpts(p))
            lam = ml.ml_mtimes(ml.pi, trigpts(n))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ndgrid, lam, th)
            ll = _out_0
            tt = _out_1
            BC1 = ml.feval(BC, ll, tt)
            if ml.ml_bool(ml.ml_eq(ml.size(BC1), 1)):
                BC1 = ml.ml_mtimes(ml.ones(n, p), ml.ml_get(BC1, 1))
            BC1 = ml.ml_transpose(trigtech.vals2coeffs(ml.ml_transpose(trigtech.vals2coeffs(BC1))))
        elif ml.ml_bool(ml.isa(BC, 'spherefun')):
            BC1 = ml.ml_transpose(ml.ml_dispatch('coeffs2', BC, n, p))
        else:
            BC1 = trigtech.alias(ml.ml_transpose(trigtech.alias(ml.ml_transpose(BC), p)), n)
        if ml.ml_bool(ml.ml_not(isNeumann)):
            BC2 = ml.ml_times(ml.ml_power(ml.ml_neg(1), ml.ml_sub(ml.ml_sub(ml.ml_colon(1, p), ml.floor(ml.ml_mrdivide(p, 2))), 1)), BC1)
            bc1 = ml.ones(1, m)
            bc2 = ml.ml_power(ml.ml_neg(1), ml.ml_colon(0, ml.ml_sub(m, 1)))
        else:
            BC2 = ml.ml_times(ml.ml_power(ml.ml_neg(1), ml.ml_sub(ml.ml_colon(1, p), ml.floor(ml.ml_mrdivide(p, 2)))), BC1)
            bc1 = ml.ml_power(ml.ml_colon(0, ml.ml_sub(m, 1)), 2)
            bc2 = ml.ml_times(ml.ml_power(ml.ml_neg(1), ml.ml_colon(1, m)), bc1)
        bc = ml.ml_vertcat(bc1, bc2)
        return ml.ml_return_n(_nargout, BC1, BC2, bc)
