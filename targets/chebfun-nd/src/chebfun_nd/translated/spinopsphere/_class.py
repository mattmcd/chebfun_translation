"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinopsphere/spinopsphere.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated.spinoperator._class import spinoperator as spinoperator
from chebfun_nd.translated._lazy import LazySymbol
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
randnfunsphere = LazySymbol('chebfun_nd.translated.randnfunsphere', 'randnfunsphere')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class spinopsphere(spinoperator):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'spinopsphere'):
            return getattr(_arg0_cls, 'spinopsphere')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(S: Any, *_varargin: Any) -> Any:
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            return S
        elif ml.ml_bool(ml.ml_eq(_nargin, 1)):
            S = ml.ml_setfield(S, 'domain', ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, 0, ml.pi))
            if ml.ml_bool(ml.ml_eq(ml.isa(ml.ml_cell_get(varargin, 1), 'char'), 1)):
                _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, parseInputs, ml.ml_cell_get(varargin, 1))
                L = _out_0
                N = _out_1
                tspan = _out_2
                u0 = _out_3
                S = ml.ml_setfield(S, 'lin', L)
                S = ml.ml_setfield(S, 'nonlin', N)
                S = ml.ml_setfield(S, 'tspan', tspan)
                S = ml.ml_setfield(S, 'init', u0)
            elif ml.ml_bool(ml.ml_eq(ml.isa(ml.ml_cell_get(varargin, 1), 'double'), 1)):
                S = ml.ml_setfield(S, 'tspan', ml.ml_cell_get(varargin, 1))
            else:
                ml.error('SPINOPSPHERE:constructor', ml.ml_horzcat('When constructing ', 'a SPINOPSPHERE with one input argument, this ', 'argument should be a STRING or a DOUBLE.'))
        else:
            ml.error('SPINOPSPHERE:constructor', 'Too many input arguments.')
        return S


def parseInputs(pdechar: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        L = ml.ml_empty()
        N = ml.ml_empty()
        tspan = ml.ml_empty()
        u0 = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(ml.strcmpi(pdechar, 'AC'), 1)):
            L = ml.ml_anon((lambda u: ml.ml_mtimes(1e-2, ml.ml_dispatch('lap', u))), '@(u)1e-2*lap(u)')
            N = ml.ml_anon((lambda u: ml.ml_sub(u, ml.ml_power(u, 3))), '@(u)u-u.^3')
            tspan = ml.ml_horzcat(0, 60)
            u0 = spherefun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_sub(ml.cosh(ml.ml_times(ml.ml_mtimes(5, x), z)), ml.ml_mtimes(10, y)))), '@(x,y,z)cos(cosh(5*x.*z)-10*y)'))
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(pdechar, 'GL'), 1)):
            L = ml.ml_anon((lambda u: ml.ml_mtimes(1e-3, ml.ml_dispatch('lap', u))), '@(u)1e-3*lap(u)')
            N = ml.ml_anon((lambda u: ml.ml_sub(u, ml.ml_times(ml.ml_mtimes(ml.ml_add(1, 1.5j), u), ml.ml_power(ml.abs(u), 2)))), '@(u)u-(1+1.5i)*u.*(abs(u).^2)')
            u0 = randnfunsphere(0.1)
            u0 = ml.ml_mrdivide(u0, ml.norm(u0, ml.inf))
            tspan = ml.ml_horzcat(0, 100)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(pdechar, 'GM'), 1)):
            L = ml.ml_anon((lambda u, v: ml.ml_vertcat(ml.ml_mtimes(4e-3, ml.ml_dispatch('lap', u)), ml.ml_mtimes(4e-2, ml.ml_dispatch('lap', v)))), '@(u,v)[4e-3*lap(u);4e-2*lap(v)]')
            N = ml.ml_anon((lambda u, v: ml.ml_vertcat(ml.ml_sub(ml.ml_rdivide(ml.ml_power(u, 2), v), u), ml.ml_sub(ml.ml_power(u, 2), v))), '@(u,v)[u.^2./v-u;u.^2-v]')
            tspan = ml.ml_horzcat(0, 80)
            u01 = ml.ml_anon((lambda x, y, z: ml.ml_add(1, ml.ml_mtimes(0.1, ml.ml_add(ml.ml_add(ml.cos(ml.ml_mtimes(20, x)), ml.cos(ml.ml_mtimes(20, z))), ml.cos(ml.ml_mtimes(20, y)))))), '@(x,y,z)1+.1*(cos(20*x)+cos(20*z)+cos(20*y))')
            u02 = ml.ml_anon((lambda x, y, z: ml.ml_sub(1, ml.ml_mtimes(0.1, ml.ml_add(ml.ml_add(ml.cos(ml.ml_mtimes(20, x)), ml.cos(ml.ml_mtimes(20, z))), ml.cos(ml.ml_mtimes(20, y)))))), '@(x,y,z)1-.1*(cos(20*x)+cos(20*z)+cos(20*y))')
            u0 = chebmatrix(ml.ml_empty())
            u0 = ml.ml_set_cow(u0, spherefun(u01), 1, 1)
            u0 = ml.ml_set_cow(u0, spherefun(u02), 2, 1)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(pdechar, 'NLS'), 1)):
            L = ml.ml_anon((lambda u: ml.ml_mtimes(1j, ml.ml_dispatch('lap', u))), '@(u)1i*lap(u)')
            N = ml.ml_anon((lambda u: ml.ml_times(ml.ml_mtimes(1j, u), ml.ml_power(ml.abs(u), 2))), '@(u)1i*u.*abs(u).^2')
            tspan = ml.ml_horzcat(0, 3)
            A = 1
            B = 1
            u0 = (lambda A=A, B=B: ml.ml_anon((lambda lam, th: ml.ml_mtimes(ml.ml_sub(ml.ml_rdivide(ml.ml_mtimes(2, ml.ml_mpower(B, 2)), ml.ml_sub(2, ml.ml_mtimes(ml.ml_mtimes(ml.sqrt(2), ml.sqrt(ml.ml_sub(2, ml.ml_mpower(B, 2)))), ml.cos(ml.ml_mtimes(ml.ml_mtimes(A, B), th))))), 1), A)), '@(lam,th)(2*B^2./(2-sqrt(2)*sqrt(2-B^2)*cos(A*B*th))-1)*A'))()
            u0 = spherefun(u0)
            u0 = ml.ml_add(ml.ml_mtimes(0.1, u0), spherefun.sphharm(8, 6))
            u0 = ml.ml_dispatch('rotate', ml.ml_mrdivide(u0, ml.norm(u0, ml.inf)), 0, ml.ml_mrdivide(ml.ml_neg(ml.pi), 4), 0)
        else:
            ml.error('SPINOPSPHERE:parseInputs', 'Unrecognized PDE.')
        return ml.ml_return_n(_nargout, L, N, tspan, u0)

# --- Bound standalone @ClassName/*.m methods ---
from . import discretize as _m_discretize
spinopsphere.discretize = _m_discretize.discretize
from . import getChebfunType as _m_getChebfunType
spinopsphere.getChebfunType = _m_getChebfunType.getChebfunType
from . import getCoeffs2ValsTransform as _m_getCoeffs2ValsTransform
spinopsphere.getCoeffs2ValsTransform = _m_getCoeffs2ValsTransform.getCoeffs2ValsTransform
from . import getDealiasingIndexes as _m_getDealiasingIndexes
spinopsphere.getDealiasingIndexes = _m_getDealiasingIndexes.getDealiasingIndexes
from . import getDimension as _m_getDimension
spinopsphere.getDimension = _m_getDimension.getDimension
from . import getGrid as _m_getGrid
spinopsphere.getGrid = _m_getGrid.getGrid
from . import getPreference as _m_getPreference
spinopsphere.getPreference = _m_getPreference.getPreference
from . import getVals2CoeffsTransform as _m_getVals2CoeffsTransform
spinopsphere.getVals2CoeffsTransform = _m_getVals2CoeffsTransform.getVals2CoeffsTransform
from . import initializeMovie as _m_initializeMovie
spinopsphere.initializeMovie = _m_initializeMovie.initializeMovie
from . import isDiag as _m_isDiag
spinopsphere.isDiag = _m_isDiag.isDiag
from . import reshapeData as _m_reshapeData
spinopsphere.reshapeData = _m_reshapeData.reshapeData
from . import reshapeGrid as _m_reshapeGrid
spinopsphere.reshapeGrid = _m_reshapeGrid.reshapeGrid
from . import updateMovie as _m_updateMovie
spinopsphere.updateMovie = _m_updateMovie.updateMovie
