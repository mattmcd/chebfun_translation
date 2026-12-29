"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/HelmholtzDecomposition.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
trigspec = LazySymbol('chebfun_target.translated.trigspec._class', 'trigspec')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def HelmholtzDecomposition(v: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(v)):
            isVempty = 1
        else:
            isVempty = ml.cellfun(ml.isempty, ml.ml_getfield(v, 'comp'), 'UniformOutput', ml.false)
            isVempty = ml.any(ml.cell2mat(isVempty))
        if ml.ml_bool(isVempty):
            ml.error('BALLFUNV:HelmholtzDecomposition:input', 'ballfunv must not have an empty component')
        if ml.ml_bool(ml.ml_eq(_nargout, 3)):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, HelmholtzDecomposition_2, v)
            f = _out_0
            Ppsi = _out_1
            Tpsi = _out_2
            varargout = ml.ml_cell((f, Ppsi, Tpsi))
        elif ml.ml_bool(ml.ml_eq(_nargout, 4)):
            _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, HelmholtzDecomposition_3, v)
            f = _out_0
            Ppsi = _out_1
            Tpsi = _out_2
            phi = _out_3
            varargout = ml.ml_cell((f, Ppsi, Tpsi, phi))
        else:
            ml.error('BALLFUNV:HelmholtzDecomposition:unknown', "Undefined function 'HelhmoltzDecomposition' for %d output arguments", _nargout)
        return ml.ml_unpack_varargout(varargout, _nargout)

def HelmholtzDecomposition_2(v: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        div_v = ml.ml_dispatch('div', v)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, div_v)
        m = _out_0
        n = _out_1
        p = _out_2
        m = ml.max(m, 5)
        n = ml.max(n, 5)
        p = ml.max(p, 5)
        v_Boundary = ComputeNormalBoundary(v, n, p)
        f = ml.ml_dispatch('helmholtz', div_v, 0, v_Boundary, m, n, p, 'neumann')
        v_1 = ml.ml_sub(v, ml.ml_dispatch('grad', f))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'PTdecomposition', v_1)
        Pv1 = _out_0
        Tv1 = _out_1
        varargout = ml.ml_cell((f, Pv1, Tv1))
        return ml.ml_unpack_varargout(varargout, _nargout)

def HelmholtzDecomposition_3(v: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        div_v = ml.ml_dispatch('div', v)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, div_v)
        m = _out_0
        n = _out_1
        p = _out_2
        m = ml.max(m, 5)
        n = ml.max(n, 5)
        p = ml.max(p, 5)
        f = ml.ml_dispatch('helmholtz', div_v, 0, ml.zeros(n, p), m, n, p)
        v_1 = ml.ml_sub(v, ml.ml_dispatch('grad', f))
        S = ml.max(ml.size(v_1), ml.ml_empty(), 1)
        m = ml.ml_get(S, 1)
        n = ml.ml_get(S, 2)
        p = ml.ml_get(S, 3)
        m = ml.max(m, 5)
        n = ml.max(n, 5)
        p = ml.max(p, 5)
        v_Boundary = ComputeNormalBoundary(v_1, n, p)
        zero = ballfun(0)
        phi = ml.ml_dispatch('helmholtz', zero, 0, v_Boundary, m, n, p, 'neumann')
        v_2 = ml.ml_sub(v_1, ml.ml_dispatch('grad', phi))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'PTdecomposition', v_2)
        Pv = _out_0
        Tv = _out_1
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, Tv)
        m = _out_0
        n = _out_1
        p = _out_2
        m = ml.max(m, 5)
        n = ml.max(n, 5)
        p = ml.max(p, 5)
        Ppsi = ml.ml_dispatch('helmholtz', ml.ml_neg(Tv), 0, ml.zeros(n, p), m, n, p)
        Tpsi = Pv
        varargout = ml.ml_cell((f, Ppsi, Tpsi, phi))
        return ml.ml_unpack_varargout(varargout, _nargout)

def ComputeNormalBoundary(v: Any = _UNSET, n: Any = _UNSET, p: Any = _UNSET) -> Any:
    v_Boundary = ml.ml_empty()
    S = ml.size(v)
    mx = ml.ml_get(S, 1, 1)
    my = ml.ml_get(S, 2, 1)
    mz = ml.ml_get(S, 3, 1)
    V = ml.ml_getfield(v, 'comp')
    Vx = ml.ml_dispatch('coeffs3', ml.ml_cell_get(V, 1), mx, n, p)
    Vy = ml.ml_dispatch('coeffs3', ml.ml_cell_get(V, 2), my, n, p)
    Vz = ml.ml_dispatch('coeffs3', ml.ml_cell_get(V, 3), mz, n, p)
    Vx = ml.reshape(ml.sum(Vx, 1), n, p)
    Vy = ml.reshape(ml.sum(Vy, 1), n, p)
    Vz = ml.reshape(ml.sum(Vz, 1), n, p)
    MsinL = trigspec.multmat(n, ml.ml_vertcat(0.5j, 0, ml.ml_neg(0.5j)))
    McosL = trigspec.multmat(n, ml.ml_vertcat(0.5, 0, 0.5))
    MsinT = trigspec.multmat(p, ml.ml_vertcat(0.5j, 0, ml.ml_neg(0.5j)))
    McosT = trigspec.multmat(p, ml.ml_vertcat(0.5, 0, 0.5))
    v_Boundary = ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_mtimes(McosL, Vx), ml.ml_transpose(MsinT)), ml.ml_mtimes(ml.ml_mtimes(MsinL, Vy), ml.ml_transpose(MsinT))), ml.ml_mtimes(Vz, ml.ml_transpose(McosT)))
    return v_Boundary
