"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/diff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
trigspec = LazySymbol('chebfun_target.translated.trigspec._class', 'trigspec')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diff(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    g = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        g = f
        return g
    dim = 1
    K = 1
    Cart = ml.true
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        pass
    elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
        dim = ml.ml_cell_get(varargin, 1)
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 3)) and ml.ml_bool(ml.isnumeric(ml.ml_cell_get(varargin, 2))))):
        dim = ml.ml_cell_get(varargin, 1)
        K = ml.ml_cell_get(varargin, 2)
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 3)) and ml.ml_bool(ml.ml_not(ml.isnumeric(ml.ml_cell_get(varargin, 2)))))):
        dim = ml.ml_cell_get(varargin, 1)
        Cart = ml.false
    else:
        dim = ml.ml_cell_get(varargin, 1)
        K = ml.ml_cell_get(varargin, 2)
        Cart = ml.false
    F = ml.ml_getfield(f, 'coeffs')
    for j in ml.ml_iter(ml.ml_colon(1, K)):
        F = onediff(F, dim, Cart)
    g = ballfun(F, 'coeffs')
    return g

def onediff(F: Any = _UNSET, dim: Any = _UNSET, Cart: Any = _UNSET) -> Any:
    Fexp = ml.ml_empty()
    dLam = ml.ml_empty()
    dR = ml.ml_empty()
    dTh = ml.ml_empty()
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, F)
    m = _out_0
    n = _out_1
    p = _out_2
    if ml.ml_bool(ml.ml_eq(Cart, ml.false)):
        if ml.ml_bool(ml.ml_eq(dim, 1)):
            DC1 = ultraS.diffmat(m, 1)
            S01 = ultraS.convertmat(m, 0, 0)
            F = ml.reshape(ml.full(ml.ml_mldivide(S01, ml.ml_mtimes(DC1, ml.reshape(F, m, ml.ml_empty())))), m, n, ml.ml_empty())
        elif ml.ml_bool(ml.ml_eq(dim, 2)):
            F = ml.ml_times(F, ml.repmat(ml.ml_mtimes(1j, ml.ml_colon(ml.ml_neg(ml.floor(ml.ml_mrdivide(n, 2))), ml.ml_sub(ml.ceil(ml.ml_mrdivide(n, 2)), 1))), m, 1, p))
        else:
            F = ml.ml_times(F, ml.repmat(ml.reshape(ml.ml_times(1j, ml.ml_colon(ml.ml_neg(ml.floor(ml.ml_mrdivide(p, 2))), ml.ml_sub(ml.ceil(ml.ml_mrdivide(p, 2)), 1))), ml.ml_horzcat(1, 1, p)), m, n, 1))
    else:
        m_tilde = ml.ml_add(m, ml.mod(m, 2))
        n_tilde = n
        p_tilde = ml.ml_add(p, ml.mod(p, 2))
        m_tilde = ml.ml_add(m_tilde, 2)
        n_tilde = ml.ml_add(n_tilde, 2)
        p_tilde = ml.ml_add(p_tilde, 2)
        Fexp = ml.zeros(m_tilde, n_tilde, p_tilde)
        Fexp = ml.ml_set_cow(Fexp, F, ml.ml_colon(1, m), ml.ml_colon(ml.ml_sub(ml.ml_add(ml.floor(ml.ml_mrdivide(n_tilde, 2)), 1), ml.floor(ml.ml_mrdivide(n, 2))), ml.ml_sub(ml.ml_add(ml.floor(ml.ml_mrdivide(n_tilde, 2)), n), ml.floor(ml.ml_mrdivide(n, 2)))), ml.ml_colon(ml.ml_sub(ml.ml_add(ml.floor(ml.ml_mrdivide(p_tilde, 2)), 1), ml.floor(ml.ml_mrdivide(p, 2))), ml.ml_sub(ml.ml_add(ml.floor(ml.ml_mrdivide(p_tilde, 2)), p), ml.floor(ml.ml_mrdivide(p, 2)))))
        dR = onediff(Fexp, 1, ml.false)
        dLam = onediff(Fexp, 2, ml.false)
        dTh = onediff(Fexp, 3, ml.false)
        Mr = ultraS.multmat(m_tilde, ml.ml_vertcat(0, 1), 0)
        MsinL = trigspec.multmat(n_tilde, ml.ml_vertcat(0.5j, 0, ml.ml_neg(0.5j)))
        McosL = trigspec.multmat(n_tilde, ml.ml_vertcat(0.5, 0, 0.5))
        MsinT = trigspec.multmat(p_tilde, ml.ml_vertcat(0.5j, 0, ml.ml_neg(0.5j)))
        McosT = trigspec.multmat(p_tilde, ml.ml_vertcat(0.5, 0, 0.5))
        if ml.ml_bool(ml.ml_eq(dim, 1)):
            dLam = ml.ml_neg(ml.reshape(ml.ml_mldivide(Mr, ml.reshape(dLam, m_tilde, ml.ml_empty())), m_tilde, n_tilde, ml.ml_empty()))
            dTh = ml.reshape(ml.ml_mldivide(Mr, ml.reshape(dTh, m_tilde, ml.ml_empty())), m_tilde, n_tilde, ml.ml_empty())
            for k in ml.ml_iter(ml.ml_colon(1, p_tilde)):
                dR = ml.ml_set_cow(dR, ml.ml_mtimes(ml.ml_get(dR, ml.ML_COLON, ml.ML_COLON, k), McosL), ml.ML_COLON, ml.ML_COLON, k)
                dLam = ml.ml_set_cow(dLam, ml.ml_mtimes(ml.ml_get(dLam, ml.ML_COLON, ml.ML_COLON, k), ml.ml_transpose(MsinL)), ml.ML_COLON, ml.ML_COLON, k)
                dTh = ml.ml_set_cow(dTh, ml.ml_mtimes(ml.ml_get(dTh, ml.ML_COLON, ml.ML_COLON, k), ml.ml_transpose(McosL)), ml.ML_COLON, ml.ML_COLON, k)
            Fexp = ml.reshape(ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.reshape(dR, ml.ml_empty(), p_tilde), ml.ml_transpose(MsinT)), ml.ml_mrdivide(ml.reshape(dLam, ml.ml_empty(), p_tilde), ml.ml_transpose(MsinT))), ml.ml_mtimes(ml.reshape(dTh, ml.ml_empty(), p_tilde), ml.ml_transpose(McosT))), m_tilde, n_tilde, p_tilde)
        elif ml.ml_bool(ml.ml_eq(dim, 2)):
            for k in ml.ml_iter(ml.ml_colon(1, p_tilde)):
                dR = ml.ml_set_cow(dR, ml.ml_mtimes(ml.ml_get(dR, ml.ML_COLON, ml.ML_COLON, k), ml.ml_transpose(MsinL)), ml.ML_COLON, ml.ML_COLON, k)
                dLam = ml.ml_set_cow(dLam, ml.ml_mtimes(ml.ml_get(dLam, ml.ML_COLON, ml.ML_COLON, k), ml.ml_transpose(McosL)), ml.ML_COLON, ml.ML_COLON, k)
                dTh = ml.ml_set_cow(dTh, ml.ml_mtimes(ml.ml_get(dTh, ml.ML_COLON, ml.ML_COLON, k), ml.ml_transpose(MsinL)), ml.ML_COLON, ml.ML_COLON, k)
            dLam = ml.reshape(ml.ml_mldivide(Mr, ml.reshape(dLam, m_tilde, ml.ml_empty())), m_tilde, n_tilde, ml.ml_empty())
            dTh = ml.reshape(ml.ml_mldivide(Mr, ml.reshape(dTh, m_tilde, ml.ml_empty())), m_tilde, n_tilde, ml.ml_empty())
            Fexp = ml.reshape(ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.reshape(dR, ml.ml_empty(), p_tilde), ml.ml_transpose(MsinT)), ml.ml_mrdivide(ml.reshape(dLam, ml.ml_empty(), p_tilde), ml.ml_transpose(MsinT))), ml.ml_mtimes(ml.reshape(dTh, ml.ml_empty(), p_tilde), ml.ml_transpose(McosT))), m_tilde, n_tilde, p_tilde)
        else:
            dTh = ml.reshape(ml.ml_mldivide(Mr, ml.reshape(dTh, m_tilde, ml.ml_empty())), m_tilde, n_tilde, ml.ml_empty())
            Fexp = ml.reshape(ml.ml_sub(ml.ml_mtimes(ml.reshape(dR, ml.ml_empty(), p_tilde), ml.ml_transpose(McosT)), ml.ml_mtimes(ml.reshape(dTh, ml.ml_empty(), p_tilde), ml.ml_transpose(MsinT))), m_tilde, n_tilde, ml.ml_empty())
        F = Fexp
    return F
