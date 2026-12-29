"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/PT2ballfunv.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')
trigspec = LazySymbol('chebfun_target.translated.trigspec._class', 'trigspec')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def PT2ballfunv(P: Any = _UNSET, T: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        Pv = ml.ml_dispatch('curl', rcurl(P))
        Tv = rcurl(T)
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell((ml.ml_add(Pv, Tv),))
        elif ml.ml_bool(ml.ml_eq(_nargout, 2)):
            varargout = ml.ml_cell((Pv, Tv))
        else:
            ml.error('BALLFUNV:PT2ballfunv:unknown', "Undefined function 'PT2ballfunv' for %d output arguments", _nargout)
        return ml.ml_unpack_varargout(varargout, _nargout)

def rcurl(P: Any = _UNSET) -> Any:
    v = ml.ml_empty()
    Vx = ml.ml_empty()
    Vy = ml.ml_empty()
    if ml.ml_bool(ml.isempty(P)):
        v = ballfunv()
        return v
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, P)
    m = _out_0
    n = _out_1
    p = _out_2
    n_tilde = n
    p_tilde = ml.ml_add(p, ml.mod(p, 2))
    n_tilde = ml.ml_add(n_tilde, 2)
    p_tilde = ml.ml_add(p_tilde, 2)
    Pexp = ml.ml_dispatch('coeffs3', P, m, n_tilde, p_tilde)
    MsinL = trigspec.multmat(n_tilde, ml.ml_vertcat(0.5j, 0, ml.ml_neg(0.5j)))
    McosL = trigspec.multmat(n_tilde, ml.ml_vertcat(0.5, 0, 0.5))
    MsinT = trigspec.multmat(p_tilde, ml.ml_vertcat(0.5j, 0, ml.ml_neg(0.5j)))
    McosT = trigspec.multmat(p_tilde, ml.ml_vertcat(0.5, 0, 0.5))
    Pl = ml.ml_times(Pexp, ml.repmat(ml.ml_mtimes(1j, ml.ml_colon(ml.ml_neg(ml.floor(ml.ml_mrdivide(n_tilde, 2))), ml.ml_sub(ml.ceil(ml.ml_mrdivide(n_tilde, 2)), 1))), m, 1, p_tilde))
    Pt = ml.ml_times(Pexp, ml.repmat(ml.reshape(ml.ml_times(1j, ml.ml_colon(ml.ml_neg(ml.floor(ml.ml_mrdivide(p_tilde, 2))), ml.ml_sub(ml.ceil(ml.ml_mrdivide(p_tilde, 2)), 1))), ml.ml_horzcat(1, 1, p_tilde)), m, n_tilde, 1))
    Pl = ml.permute(Pl, ml.ml_horzcat(2, 3, 1))
    Pt = ml.permute(Pt, ml.ml_horzcat(2, 3, 1))
    Vx = ml.zeros(n_tilde, p_tilde, m)
    Vy = ml.zeros(n_tilde, p_tilde, m)
    Vz = ml.ml_neg(Pl)
    for k in ml.ml_iter(ml.ml_colon(1, m)):
        Vx = ml.ml_set_cow(Vx, ml.ml_add(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(McosL, ml.ml_get(Pl, ml.ML_COLON, ml.ML_COLON, k)), ml.ml_transpose(McosT)), ml.ml_transpose(MsinT)), ml.ml_mtimes(MsinL, ml.ml_get(Pt, ml.ML_COLON, ml.ML_COLON, k))), ml.ML_COLON, ml.ML_COLON, k)
        Vy = ml.ml_set_cow(Vy, ml.ml_sub(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(MsinL, ml.ml_get(Pl, ml.ML_COLON, ml.ML_COLON, k)), ml.ml_transpose(McosT)), ml.ml_transpose(MsinT)), ml.ml_mtimes(McosL, ml.ml_get(Pt, ml.ML_COLON, ml.ML_COLON, k))), ml.ML_COLON, ml.ML_COLON, k)
    Vx = ml.permute(Vx, ml.ml_horzcat(3, 1, 2))
    Vy = ml.permute(Vy, ml.ml_horzcat(3, 1, 2))
    Vz = ml.permute(Vz, ml.ml_horzcat(3, 1, 2))
    Vx = ballfun(Vx, 'coeffs')
    Vy = ballfun(Vy, 'coeffs')
    Vz = ballfun(Vz, 'coeffs')
    v = ballfunv(Vx, Vy, Vz)
    return v
