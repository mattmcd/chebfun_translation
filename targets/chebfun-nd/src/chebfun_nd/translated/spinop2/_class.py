"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinop2/spinop2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated.spinoperator._class import spinoperator as spinoperator
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
randnfun2 = LazySymbol('chebfun_nd.translated.randnfun2', 'randnfun2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class spinop2(spinoperator):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'spinop2'):
            return getattr(_arg0_cls, 'spinop2')(*args)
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
            if ml.ml_bool(ml.ml_eq(ml.isa(ml.ml_cell_get(varargin, 1), 'char'), 1)):
                _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, parseInputs, ml.ml_cell_get(varargin, 1))
                L = _out_0
                N = _out_1
                dom = _out_2
                tspan = _out_3
                u0 = _out_4
                S = ml.ml_setfield(S, 'lin', L)
                S = ml.ml_setfield(S, 'nonlin', N)
                S = ml.ml_setfield(S, 'domain', dom)
                S = ml.ml_setfield(S, 'tspan', tspan)
                S = ml.ml_setfield(S, 'init', u0)
            else:
                ml.error('SPINOP2:constructor', ml.ml_horzcat('When constructing a ', 'SPINOP2 with one input argument, this argument ', 'should be a STRING.'))
        elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
            countDouble = 0
            for j in ml.ml_iter(ml.ml_colon(1, _nargin)):
                item = ml.ml_cell_get(varargin, j)
                if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.isa(item, 'double'), 1)) and ml.ml_bool(ml.ml_eq(countDouble, 0)))):
                    S = ml.ml_setfield(S, 'domain', item)
                    countDouble = 1
                elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.isa(item, 'double'), 1)) and ml.ml_bool(ml.ml_eq(countDouble, 1)))):
                    S = ml.ml_setfield(S, 'tspan', item)
                else:
                    ml.error('SPINOP2:constructor', ml.ml_horzcat('When constructing a ', 'SPINOP2 with two input arguments, these arguments ', 'should be DOUBLE.'))
        else:
            ml.error('SPINOP2:constructor', 'Too many input arguments.')
        return S


def parseInputs(pdechar: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        L = ml.ml_empty()
        N = ml.ml_empty()
        dom = ml.ml_empty()
        tspan = ml.ml_empty()
        u0 = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(ml.strcmpi(pdechar, 'GL'), 1)):
            L = ml.ml_anon((lambda u: ml.ml_dispatch('lap', u)), '@(u)lap(u)')
            N = ml.ml_anon((lambda u: ml.ml_sub(u, ml.ml_times(ml.ml_mtimes(ml.ml_add(1, 1.5j), u), ml.ml_power(ml.abs(u), 2)))), '@(u)u-(1+1.5i)*u.*(abs(u).^2)')
            dom = ml.ml_horzcat(0, 100, 0, 100)
            tspan = ml.ml_horzcat(0, 100)
            u0 = randnfun2(4, dom, 'trig')
            u0 = ml.ml_mrdivide(u0, ml.norm(u0, ml.inf))
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(pdechar, 'GS'), 1)):
            L = ml.ml_anon((lambda u, v: ml.ml_vertcat(ml.ml_mtimes(2e-5, ml.ml_dispatch('lap', u)), ml.ml_mtimes(1e-5, ml.ml_dispatch('lap', v)))), '@(u,v)[2e-5*lap(u);1e-5*lap(v)]')
            F = 0.030
            K = 0.057
            N = (lambda F=F, K=K: ml.ml_anon((lambda u, v: ml.ml_vertcat(ml.ml_sub(ml.ml_mtimes(F, ml.ml_sub(1, u)), ml.ml_times(u, ml.ml_power(v, 2))), ml.ml_add(ml.ml_mtimes(ml.ml_neg(ml.ml_add(F, K)), v), ml.ml_times(u, ml.ml_power(v, 2))))), '@(u,v)[F*(1-u)-u.*v.^2;-(F+K)*v+u.*v.^2]'))()
            G = 1
            dom = ml.ml_mtimes(G, ml.ml_horzcat(0, 1, 0, 1))
            tspan = ml.ml_horzcat(0, 5000)
            u01 = (lambda G=G: ml.ml_anon((lambda x, y: ml.ml_sub(1, ml.exp(ml.ml_mtimes(ml.ml_neg(100), ml.ml_add(ml.ml_power(ml.ml_sub(x, ml.ml_mrdivide(G, 2.05)), 2), ml.ml_power(ml.ml_sub(y, ml.ml_mrdivide(G, 2.05)), 2)))))), '@(x,y)1-exp(-100*((x-G/2.05).^2+(y-G/2.05).^2))'))()
            u01 = chebfun2(u01, dom, 'trig')
            u02 = (lambda G=G: ml.ml_anon((lambda x, y: ml.exp(ml.ml_mtimes(ml.ml_neg(100), ml.ml_add(ml.ml_power(ml.ml_sub(x, ml.ml_mrdivide(G, 2)), 2), ml.ml_mtimes(2, ml.ml_power(ml.ml_sub(y, ml.ml_mrdivide(G, 2)), 2)))))), '@(x,y)exp(-100*((x-G/2).^2+2*(y-G/2).^2))'))()
            u02 = chebfun2(u02, dom, 'trig')
            u0 = ml.ml_vertcat(u01, u02)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(pdechar, 'GSspots'), 1)):
            L = ml.ml_anon((lambda u, v: ml.ml_vertcat(ml.ml_mtimes(2e-5, ml.ml_dispatch('lap', u)), ml.ml_mtimes(1e-5, ml.ml_dispatch('lap', v)))), '@(u,v)[2e-5*lap(u);1e-5*lap(v)]')
            F = 0.026
            K = 0.059
            N = (lambda F=F, K=K: ml.ml_anon((lambda u, v: ml.ml_vertcat(ml.ml_sub(ml.ml_mtimes(F, ml.ml_sub(1, u)), ml.ml_times(u, ml.ml_power(v, 2))), ml.ml_add(ml.ml_mtimes(ml.ml_neg(ml.ml_add(F, K)), v), ml.ml_times(u, ml.ml_power(v, 2))))), '@(u,v)[F*(1-u)-u.*v.^2;-(F+K)*v+u.*v.^2]'))()
            G = 1
            dom = ml.ml_mtimes(G, ml.ml_horzcat(0, 1, 0, 1))
            tspan = ml.ml_horzcat(0, 5000)
            u01 = (lambda G=G: ml.ml_anon((lambda x, y: ml.ml_sub(1, ml.exp(ml.ml_mtimes(ml.ml_neg(100), ml.ml_add(ml.ml_power(ml.ml_sub(x, ml.ml_mrdivide(G, 2.05)), 2), ml.ml_power(ml.ml_sub(y, ml.ml_mrdivide(G, 2.05)), 2)))))), '@(x,y)1-exp(-100*((x-G/2.05).^2+(y-G/2.05).^2))'))()
            u01 = chebfun2(u01, dom, 'trig')
            u02 = (lambda G=G: ml.ml_anon((lambda x, y: ml.exp(ml.ml_mtimes(ml.ml_neg(100), ml.ml_add(ml.ml_power(ml.ml_sub(x, ml.ml_mrdivide(G, 2)), 2), ml.ml_mtimes(2, ml.ml_power(ml.ml_sub(y, ml.ml_mrdivide(G, 2)), 2)))))), '@(x,y)exp(-100*((x-G/2).^2+2*(y-G/2).^2))'))()
            u02 = chebfun2(u02, dom, 'trig')
            u0 = ml.ml_vertcat(u01, u02)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(pdechar, 'SCHNAK'), 1)):
            L = ml.ml_anon((lambda u, v: ml.ml_vertcat(ml.ml_dispatch('lap', u), ml.ml_mtimes(10, ml.ml_dispatch('lap', v)))), '@(u,v)[lap(u);10*lap(v)]')
            N = ml.ml_anon((lambda u, v: ml.ml_vertcat(ml.ml_mtimes(3, ml.ml_add(ml.ml_sub(0.1, u), ml.ml_times(ml.ml_power(u, 2), v))), ml.ml_mtimes(3, ml.ml_sub(0.9, ml.ml_times(ml.ml_power(u, 2), v))))), '@(u,v)[3*(.1-u+u.^2.*v);3*(.9-u.^2.*v)]')
            G = 50
            dom = ml.ml_mtimes(G, ml.ml_horzcat(0, 1, 0, 1))
            tspan = ml.ml_horzcat(0, 500)
            u01 = (lambda G=G: ml.ml_anon((lambda x, y: ml.ml_sub(1, ml.exp(ml.ml_mtimes(ml.ml_neg(2), ml.ml_add(ml.ml_power(ml.ml_sub(x, ml.ml_mrdivide(G, 2.15)), 2), ml.ml_power(ml.ml_sub(y, ml.ml_mrdivide(G, 2.15)), 2)))))), '@(x,y)1-exp(-2*((x-G/2.15).^2+(y-G/2.15).^2))'))()
            u01 = chebfun2(u01, dom, 'trig')
            u02 = (lambda G=G: ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_mrdivide(0.9, ml.ml_mpower(ml.ml_add(0.1, 0.9), 2)), ml.exp(ml.ml_mtimes(ml.ml_neg(2), ml.ml_add(ml.ml_power(ml.ml_sub(x, ml.ml_mrdivide(G, 2)), 2), ml.ml_mtimes(2, ml.ml_power(ml.ml_sub(y, ml.ml_mrdivide(G, 2)), 2))))))), '@(x,y).9/(.1+.9)^2+exp(-2*((x-G/2).^2+2*(y-G/2).^2))'))()
            u02 = chebfun2(u02, dom, 'trig')
            u0 = ml.ml_vertcat(u01, u02)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(pdechar, 'SH'), 1)):
            L = ml.ml_anon((lambda u: ml.ml_sub(ml.ml_mtimes(ml.ml_neg(2), ml.ml_dispatch('lap', u)), ml.ml_dispatch('biharm', u))), '@(u)-2*lap(u)-biharm(u)')
            N = ml.ml_anon((lambda u: ml.ml_sub(ml.ml_mtimes(ml.ml_neg(0.9), u), ml.ml_power(u, 3))), '@(u)-.9*u-u.^3')
            G = 50
            dom = ml.ml_mtimes(G, ml.ml_horzcat(0, 1, 0, 1))
            tspan = ml.ml_horzcat(0, 800)
            u0 = randnfun2(4, dom, 'trig')
            u0 = ml.ml_mrdivide(u0, ml.norm(u0, ml.inf))
        else:
            ml.error('SPINOP2:parseInputs', 'Unrecognized PDE.')
        return ml.ml_return_n(_nargout, L, N, dom, tspan, u0)

# --- Bound standalone @ClassName/*.m methods ---
from . import discretize as _m_discretize
spinop2.discretize = _m_discretize.discretize
from . import getChebfunType as _m_getChebfunType
spinop2.getChebfunType = _m_getChebfunType.getChebfunType
from . import getCoeffs2ValsTransform as _m_getCoeffs2ValsTransform
spinop2.getCoeffs2ValsTransform = _m_getCoeffs2ValsTransform.getCoeffs2ValsTransform
from . import getDealiasingIndexes as _m_getDealiasingIndexes
spinop2.getDealiasingIndexes = _m_getDealiasingIndexes.getDealiasingIndexes
from . import getDimension as _m_getDimension
spinop2.getDimension = _m_getDimension.getDimension
from . import getGrid as _m_getGrid
spinop2.getGrid = _m_getGrid.getGrid
from . import getPreference as _m_getPreference
spinop2.getPreference = _m_getPreference.getPreference
from . import getVals2CoeffsTransform as _m_getVals2CoeffsTransform
spinop2.getVals2CoeffsTransform = _m_getVals2CoeffsTransform.getVals2CoeffsTransform
from . import initializeMovie as _m_initializeMovie
spinop2.initializeMovie = _m_initializeMovie.initializeMovie
from . import isDiag as _m_isDiag
spinop2.isDiag = _m_isDiag.isDiag
from . import reshapeData as _m_reshapeData
spinop2.reshapeData = _m_reshapeData.reshapeData
from . import reshapeGrid as _m_reshapeGrid
spinop2.reshapeGrid = _m_reshapeGrid.reshapeGrid
from . import updateMovie as _m_updateMovie
spinop2.updateMovie = _m_updateMovie.updateMovie
