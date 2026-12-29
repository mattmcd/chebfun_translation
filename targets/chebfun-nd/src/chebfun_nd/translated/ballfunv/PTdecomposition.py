"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/PTdecomposition.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
trigspec = LazySymbol('chebfun_target.translated.trigspec._class', 'trigspec')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def PTdecomposition(v: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        RhsP = ml.ml_empty()
        RhsT = ml.ml_empty()
        if ml.ml_bool(ml.isempty(v)):
            isVempty = 1
        else:
            isVempty = ml.cellfun(ml.isempty, ml.ml_getfield(v, 'comp'), 'UniformOutput', ml.false)
            isVempty = ml.any(ml.cell2mat(isVempty))
        if ml.ml_bool(isVempty):
            ml.error('BALLFUNV:PTdecomposition:input', 'ballfunv must not have an empty component')
        if ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_dispatch('div', v)), 1e-8)):
            ml.warning('CHEBFUN:BALLFUN:PTdecomposition: the vector field is not divergence-free')
        S = ml.max(ml.size(v), ml.ml_empty(), 1)
        m = ml.ml_add(ml.ml_get(S, 1), 1)
        n = ml.ml_add(ml.ml_get(S, 2), 2)
        p = ml.ml_add(ml.ml_get(S, 3), 6)
        Mr = ultraS.multmat(m, ml.ml_vertcat(0, 1), 0)
        MsinL = trigspec.multmat(n, ml.ml_vertcat(0.5j, 0, ml.ml_neg(0.5j)))
        McosL = trigspec.multmat(n, ml.ml_vertcat(0.5, 0, 0.5))
        DF1L = ml.ml_mtimes(1j, ml.spdiags(ml.ml_ctranspose(ml.ml_colon(ml.ml_neg(ml.floor(ml.ml_mrdivide(n, 2))), ml.floor(ml.ml_mrdivide(n, 2)))), 0, n, n))
        MsinT = trigspec.multmat(p, ml.ml_vertcat(0.5j, 0, ml.ml_neg(0.5j)))
        Msin2T = trigspec.multmat(p, ml.ml_vertcat(ml.ml_neg(0.25), 0, 0.5, 0, ml.ml_neg(0.25)))
        McossinT = trigspec.multmat(p, ml.ml_vertcat(0.25j, 0, 0, 0, ml.ml_neg(0.25j)))
        Msin2cosT = trigspec.multmat(p, ml.ml_vertcat(ml.ml_neg(0.125), 0, 0.125, 0, 0.125, 0, ml.ml_neg(0.125)))
        Msin3T = trigspec.multmat(p, ml.ml_vertcat(ml.ml_neg(.125j), 0, .375j, 0, ml.ml_neg(.375j), 0, .125j))
        DF1T = ml.ml_mtimes(1j, ml.spdiags(ml.ml_ctranspose(ml.ml_colon(ml.ml_neg(ml.floor(ml.ml_mrdivide(p, 2))), ml.floor(ml.ml_mrdivide(p, 2)))), 0, p, p))
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_cell_get, ml.ml_getfield(v, 'comp', False), ml.ML_COLON)
        Vx = _out_0
        Vy = _out_1
        Vz = _out_2
        Vx = ml.ml_dispatch('coeffs3', Vx, m, n, p)
        Vy = ml.ml_dispatch('coeffs3', Vy, m, n, p)
        Vz = ml.ml_dispatch('coeffs3', Vz, m, n, p)
        Vx = ml.permute(Vx, ml.ml_horzcat(2, 3, 1))
        Vy = ml.permute(Vy, ml.ml_horzcat(2, 3, 1))
        Vz = ml.permute(Vz, ml.ml_horzcat(2, 3, 1))
        RhsP = ml.zeros(ml.size(Vx))
        RhsT = ml.zeros(ml.size(Vx))
        for k in ml.ml_iter(ml.ml_colon(1, m)):
            RhsP = ml.ml_set_cow(RhsP, ml.ml_sub(ml.ml_sub(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(McosL), ml.ml_get(Vx, ml.ML_COLON, ml.ML_COLON, k)), ml.ml_transpose(Msin3T)), ml.ml_mtimes(ml.ml_mtimes(MsinL, ml.ml_get(Vy, ml.ML_COLON, ml.ML_COLON, k)), ml.ml_transpose(Msin3T))), ml.ml_mtimes(ml.ml_get(Vz, ml.ML_COLON, ml.ML_COLON, k), ml.ml_transpose(Msin2cosT))), ml.ML_COLON, ml.ML_COLON, k)
            RhsT = ml.ml_set_cow(RhsT, ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_add(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(MsinL, ml.ml_get(Vx, ml.ML_COLON, ml.ML_COLON, k)), ml.ml_transpose(MsinT)), ml.ml_transpose(DF1T)), ml.ml_transpose(MsinT)), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(DF1L, McosL), ml.ml_get(Vx, ml.ML_COLON, ml.ML_COLON, k)), ml.ml_transpose(McossinT))), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(McosL, ml.ml_get(Vy, ml.ML_COLON, ml.ML_COLON, k)), ml.ml_transpose(MsinT)), ml.ml_transpose(DF1T)), ml.ml_transpose(MsinT))), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(DF1L, MsinL), ml.ml_get(Vy, ml.ML_COLON, ml.ML_COLON, k)), ml.ml_transpose(McossinT))), ml.ml_mtimes(ml.ml_mtimes(DF1L, ml.ml_get(Vz, ml.ML_COLON, ml.ML_COLON, k)), ml.ml_transpose(Msin2T))), ml.ML_COLON, ml.ML_COLON, k)
        RhsP = ml.permute(RhsP, ml.ml_horzcat(3, 1, 2))
        RhsT = ml.permute(RhsT, ml.ml_horzcat(3, 1, 2))
        for k in ml.ml_iter(ml.ml_colon(1, p)):
            RhsP = ml.ml_set_cow(RhsP, ml.ml_mtimes(Mr, ml.ml_get(RhsP, ml.ML_COLON, ml.ML_COLON, k)), ml.ML_COLON, ml.ML_COLON, k)
        P = PTequation(ballfun(RhsP, 'coeffs'))
        T = PTequation(ballfun(RhsT, 'coeffs'))
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell((ml.ml_horzcat(P, T),))
        else:
            varargout = ml.ml_cell((P, T))
        return ml.ml_unpack_varargout(varargout, _nargout)

def PTequation(f: Any = _UNSET) -> Any:
    u = ml.ml_empty()
    CFS = ml.ml_empty()
    Lthlam = ml.ml_empty()
    ff = ml.ml_empty()
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, f)
    m = _out_0
    n = _out_1
    p = _out_2
    F = ml.ml_getfield(f, 'coeffs')
    ord = ml.ml_horzcat(3, 1, 2)
    F = ml.permute(F, ord)
    Msin2 = trigspec.multmat(p, ml.ml_vertcat(ml.ml_neg(0.25), 0, 0.5, 0, ml.ml_neg(0.25)))
    DF1 = ml.ml_mtimes(1j, ml.spdiags(ml.ml_ctranspose(ml.ml_colon(ml.ml_neg(ml.floor(ml.ml_mrdivide(p, 2))), ml.floor(ml.ml_mrdivide(p, 2)))), 0, p, p))
    DF2 = trigspec.diffmat(p, 2)
    Mcossin = trigspec.multmat(p, ml.ml_vertcat(.25j, 0, 0, 0, ml.ml_neg(.25j)))
    I = ml.speye(p, p)
    DF2lam = trigspec.diffmat(n, 2)
    Lth = ml.ml_add(ml.ml_mtimes(Msin2, DF2), ml.ml_mtimes(Mcossin, DF1))
    CFS = ml.zeros(p, m, n)
    ListFourierMode = ml.ml_empty()
    for k in ml.ml_iter(ml.ml_colon(1, n)):
        if ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_get(F, ml.ML_COLON, ml.ML_COLON, k), ml.inf), 1e-16)):
            ListFourierMode = ml.ml_horzcat(ListFourierMode, k)
    for k in ml.ml_iter(ListFourierMode):
        ff = ml.ml_get(F, ml.ML_COLON, ml.ML_COLON, k)
        Lthlam = ml.ml_add(Lth, ml.ml_mtimes(ml.ml_get(DF2lam, k, k), I))
        if ml.ml_bool(ml.ml_eq(k, ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1))):
            Lthlam = ml.ml_set_cow(Lthlam, ml.zeros(1, p), ml.ml_add(ml.floor(ml.ml_mrdivide(p, 2)), 1), ml.ML_COLON)
            Lthlam = ml.ml_set_cow(Lthlam, 1, ml.ml_add(ml.floor(ml.ml_mrdivide(p, 2)), 1), ml.ml_add(ml.floor(ml.ml_mrdivide(p, 2)), 1))
            ff = ml.ml_set_cow(ff, ml.zeros(1, m), ml.ml_add(ml.floor(ml.ml_mrdivide(p, 2)), 1), ml.ML_COLON)
        ListChebyshev = ml.ml_empty()
        for i in ml.ml_iter(ml.ml_colon(1, m)):
            if ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_get(ff, ml.ML_COLON, i), ml.inf), 1e-16)):
                ListChebyshev = ml.ml_horzcat(ListChebyshev, i)
        CFS = ml.ml_set_cow(CFS, ml.ml_mldivide(Lthlam, ml.ml_get(ff, ml.ML_COLON, ListChebyshev)), ml.ML_COLON, ListChebyshev, k)
    ord = ml.ml_horzcat(2, 3, 1)
    CFS = ml.permute(CFS, ord)
    u = ballfun(CFS, 'coeffs')
    return u
