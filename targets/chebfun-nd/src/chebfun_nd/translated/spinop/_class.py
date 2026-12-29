"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinop/spinop.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated.spinoperator._class import spinoperator as spinoperator
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class spinop(spinoperator):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'spinop'):
            return getattr(_arg0_cls, 'spinop')(*args)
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
                ml.error('SPINOP:constructor', ml.ml_horzcat('When constructing a ', 'SPINOP with one input argument, this argument ', 'should be a STRING.'))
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
                    ml.error('SPINOP:constructor', ml.ml_horzcat('When constructing a ', 'SPINOP with two input arguments, these arguments ', 'should be DOUBLE.'))
        else:
            ml.error('SPINOP:constructor', 'Too many input arguments.')
        return S


def parseInputs(pdechar: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        L = ml.ml_empty()
        N = ml.ml_empty()
        dom = ml.ml_empty()
        tspan = ml.ml_empty()
        u0 = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(ml.strcmpi(pdechar, 'AC'), 1)):
            L = ml.ml_anon((lambda u: ml.ml_mtimes(5e-3, ml.diff(u, 2))), '@(u)5e-3*diff(u,2)')
            N = ml.ml_anon((lambda u: ml.ml_sub(u, ml.ml_power(u, 3))), '@(u)u-u.^3')
            dom = ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi))
            tspan = ml.ml_horzcat(0, 500)
            u0 = ml.ml_anon((lambda x: ml.ml_add(ml.ml_add(ml.ml_sub(ml.ml_mtimes(ml.ml_mrdivide(1, 3), ml.tanh(ml.ml_mtimes(2, ml.sin(x)))), ml.exp(ml.ml_mtimes(ml.ml_neg(23.5), ml.ml_power(ml.ml_sub(x, ml.ml_mrdivide(ml.pi, 2)), 2)))), ml.exp(ml.ml_mtimes(ml.ml_neg(27), ml.ml_power(ml.ml_sub(x, 4.2), 2)))), ml.exp(ml.ml_mtimes(ml.ml_neg(38), ml.ml_power(ml.ml_sub(x, 5.4), 2))))), '@(x)1/3*tanh(2*sin(x))-exp(-23.5*(x-pi/2).^2)+exp(-27*(x-4.2).^2)+exp(-38*(x-5.4).^2)')
            u0 = chebfun(u0, dom, 'trig')
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(pdechar, 'Burg'), 1)):
            L = ml.ml_anon((lambda u: ml.ml_mtimes(1e-3, ml.diff(u, 2))), '@(u)1e-3*diff(u,2)')
            N = ml.ml_anon((lambda u: ml.ml_mtimes(ml.ml_neg(0.5), ml.diff(ml.ml_power(u, 2)))), '@(u)-.5*diff(u.^2)')
            dom = ml.ml_horzcat(ml.ml_neg(1), 1)
            tspan = ml.ml_horzcat(0, 20)
            u0 = chebfun('(1-x.^2).*exp(-30.*(x+1/2).^2)', dom, 'trig')
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(pdechar, 'BZ'), 1)):
            L = ml.ml_anon((lambda u, v, w: ml.ml_vertcat(ml.ml_mtimes(1e-5, ml.diff(u, 2)), ml.ml_mtimes(2e-5, ml.diff(v, 2)), ml.ml_mtimes(1e-5, ml.diff(w, 2)))), '@(u,v,w)[1e-5*diff(u,2);2e-5*diff(v,2);1e-5*diff(w,2)]')
            N = ml.ml_anon((lambda u, v, w: ml.ml_vertcat(ml.ml_sub(ml.ml_sub(ml.ml_add(u, v), ml.ml_times(u, v)), ml.ml_power(u, 2)), ml.ml_sub(ml.ml_sub(w, v), ml.ml_times(u, v)), ml.ml_sub(u, w))), '@(u,v,w)[u+v-u.*v-u.^2;w-v-u.*v;u-w]')
            dom = ml.ml_horzcat(ml.ml_neg(1), 1)
            tspan = ml.ml_horzcat(0, 30)
            u01 = chebfun(ml.ml_anon((lambda x: ml.exp(ml.ml_mtimes(ml.ml_neg(100), ml.ml_power(ml.ml_add(x, 0.5), 2)))), '@(x)exp(-100*(x+.5).^2)'), dom, 'trig')
            u02 = chebfun(ml.ml_anon((lambda x: ml.exp(ml.ml_mtimes(ml.ml_neg(100), ml.ml_power(x, 2)))), '@(x)exp(-100*x.^2)'), dom, 'trig')
            u03 = chebfun(ml.ml_anon((lambda x: ml.exp(ml.ml_mtimes(ml.ml_neg(100), ml.ml_power(ml.ml_sub(x, 0.5), 2)))), '@(x)exp(-100*(x-.5).^2)'), dom, 'trig')
            u0 = ml.ml_vertcat(u01, u02, u03)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(pdechar, 'CH'), 1)):
            L = ml.ml_anon((lambda u: ml.ml_mtimes(ml.ml_neg(1e-2), ml.ml_add(ml.diff(u, 2), ml.ml_mtimes(1e-3, ml.diff(u, 4))))), '@(u)-1e-2*(diff(u,2)+1e-3*diff(u,4))')
            N = ml.ml_anon((lambda u: ml.ml_mtimes(1e-2, ml.diff(ml.ml_power(u, 3), 2))), '@(u)1e-2*diff(u.^3,2)')
            dom = ml.ml_horzcat(ml.ml_neg(1), 1)
            tspan = ml.ml_horzcat(0, 100)
            u0 = chebfun('1/5*(sin(4*pi*x)).^5 - 4/5*sin(pi*x)', dom, 'trig')
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(pdechar, 'GS'), 1)):
            L = ml.ml_anon((lambda u, v: ml.ml_vertcat(ml.diff(u, 2), ml.ml_mtimes(1e-2, ml.diff(v, 2)))), '@(u,v)[diff(u,2);1e-2*diff(v,2)]')
            N = ml.ml_anon((lambda u, v: ml.ml_vertcat(ml.ml_sub(ml.ml_mtimes(2e-2, ml.ml_sub(1, u)), ml.ml_times(u, ml.ml_power(v, 2))), ml.ml_add(ml.ml_mtimes(ml.ml_neg(8.62e-2), v), ml.ml_times(u, ml.ml_power(v, 2))))), '@(u,v)[2e-2*(1-u)-u.*v.^2;-8.62e-2*v+u.*v.^2]')
            G = 50
            dom = ml.ml_mtimes(G, ml.ml_horzcat(ml.ml_neg(1), 1))
            tspan = ml.ml_horzcat(0, 8000)
            u01 = chebfun((lambda G=G: ml.ml_anon((lambda x: ml.ml_sub(1, ml.ml_mtimes(ml.ml_mrdivide(1, 2), ml.ml_power(ml.sin(ml.ml_mrdivide(ml.ml_mtimes(ml.pi, ml.ml_sub(x, G)), ml.ml_mtimes(2, G))), 100)))), '@(x)1-1/2*sin(pi*(x-G)/(2*G)).^100'))(), dom, 'trig')
            u02 = chebfun((lambda G=G: ml.ml_anon((lambda x: ml.ml_mtimes(ml.ml_mrdivide(1, 4), ml.ml_power(ml.sin(ml.ml_mrdivide(ml.ml_mtimes(ml.pi, ml.ml_sub(x, G)), ml.ml_mtimes(2, G))), 100))), '@(x)1/4*sin(pi*(x-G)/(2*G)).^100'))(), dom, 'trig')
            u0 = ml.ml_vertcat(u01, u02)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(pdechar, 'KdV'), 1)):
            L = ml.ml_anon((lambda u: ml.ml_neg(ml.diff(u, 3))), '@(u)-diff(u,3)')
            N = ml.ml_anon((lambda u: ml.ml_mtimes(ml.ml_neg(0.5), ml.diff(ml.ml_power(u, 2)))), '@(u)-.5*diff(u.^2)')
            dom = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)
            A = 25
            B = 16
            tspan = ml.ml_horzcat(0, 0.03015)
            u0 = (lambda A=A, B=B: ml.ml_anon((lambda x: ml.ml_add(ml.ml_mtimes(ml.ml_mtimes(3, ml.ml_mpower(A, 2)), ml.ml_power(ml.sech(ml.ml_mtimes(ml.ml_mtimes(0.5, A), ml.ml_add(x, 2))), 2)), ml.ml_mtimes(ml.ml_mtimes(3, ml.ml_mpower(B, 2)), ml.ml_power(ml.sech(ml.ml_mtimes(ml.ml_mtimes(0.5, B), ml.ml_add(x, 1))), 2)))), '@(x)3*A^2*sech(.5*A*(x+2)).^2+3*B^2*sech(.5*B*(x+1)).^2'))()
            u0 = chebfun(u0, dom, 'trig')
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(pdechar, 'KS'), 1)):
            L = ml.ml_anon((lambda u: ml.ml_sub(ml.ml_neg(ml.diff(u, 2)), ml.diff(u, 4))), '@(u)-diff(u,2)-diff(u,4)')
            N = ml.ml_anon((lambda u: ml.ml_mtimes(ml.ml_neg(0.5), ml.diff(ml.ml_power(u, 2)))), '@(u)-.5*diff(u.^2)')
            dom = ml.ml_horzcat(0, ml.ml_mtimes(32, ml.pi))
            tspan = ml.ml_horzcat(0, 200)
            u0 = chebfun('cos(x/16).*(1 + sin((x-1)/16))', dom, 'trig')
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(pdechar, 'Niko'), 1)):
            L = ml.ml_anon((lambda u: ml.ml_add(ml.ml_add(ml.ml_mtimes(0.1, ml.diff(u, 2)), ml.diff(u, 4)), ml.diff(u, 6))), '@(u).1*diff(u,2)+diff(u,4)+diff(u,6)')
            N = ml.ml_anon((lambda u: ml.ml_mtimes(ml.ml_neg(0.5), ml.diff(ml.ml_power(u, 2)))), '@(u)-.5*diff(u.^2)')
            dom = ml.ml_horzcat(0, ml.ml_mtimes(32, ml.pi))
            tspan = ml.ml_horzcat(0, 300)
            u0 = chebfun('cos(x/16).*(1 + sin((x-1)/16))', dom, 'trig')
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(pdechar, 'NLS'), 1)):
            L = ml.ml_anon((lambda u: ml.ml_mtimes(1j, ml.diff(u, 2))), '@(u)1i*diff(u,2)')
            N = ml.ml_anon((lambda u: ml.ml_times(ml.ml_mtimes(1j, ml.ml_power(ml.abs(u), 2)), u)), '@(u)1i*abs(u).^2.*u')
            dom = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)
            tspan = ml.ml_horzcat(0, 20)
            A = 1
            B = 1
            u0 = (lambda A=A, B=B: ml.ml_anon((lambda x: ml.ml_mtimes(ml.ml_sub(ml.ml_rdivide(ml.ml_mtimes(2, ml.ml_mpower(B, 2)), ml.ml_sub(2, ml.ml_mtimes(ml.ml_mtimes(ml.sqrt(2), ml.sqrt(ml.ml_sub(2, ml.ml_mpower(B, 2)))), ml.cos(ml.ml_mtimes(ml.ml_mtimes(A, B), x))))), 1), A)), '@(x)(2*B^2./(2-sqrt(2)*sqrt(2-B^2)*cos(A*B*x))-1)*A'))()
            u0 = chebfun(u0, dom, 'trig')
        else:
            ml.error('SPINOP:parseInputs', 'Unrecognized PDE.')
        return ml.ml_return_n(_nargout, L, N, dom, tspan, u0)

# --- Bound standalone @ClassName/*.m methods ---
from . import discretize as _m_discretize
spinop.discretize = _m_discretize.discretize
from . import getChebfunType as _m_getChebfunType
spinop.getChebfunType = _m_getChebfunType.getChebfunType
from . import getCoeffs2ValsTransform as _m_getCoeffs2ValsTransform
spinop.getCoeffs2ValsTransform = _m_getCoeffs2ValsTransform.getCoeffs2ValsTransform
from . import getDealiasingIndexes as _m_getDealiasingIndexes
spinop.getDealiasingIndexes = _m_getDealiasingIndexes.getDealiasingIndexes
from . import getDimension as _m_getDimension
spinop.getDimension = _m_getDimension.getDimension
from . import getGrid as _m_getGrid
spinop.getGrid = _m_getGrid.getGrid
from . import getPreference as _m_getPreference
spinop.getPreference = _m_getPreference.getPreference
from . import getVals2CoeffsTransform as _m_getVals2CoeffsTransform
spinop.getVals2CoeffsTransform = _m_getVals2CoeffsTransform.getVals2CoeffsTransform
from . import initializeMovie as _m_initializeMovie
spinop.initializeMovie = _m_initializeMovie.initializeMovie
from . import isDiag as _m_isDiag
spinop.isDiag = _m_isDiag.isDiag
from . import reshapeData as _m_reshapeData
spinop.reshapeData = _m_reshapeData.reshapeData
from . import reshapeGrid as _m_reshapeGrid
spinop.reshapeGrid = _m_reshapeGrid.reshapeGrid
from . import updateMovie as _m_updateMovie
spinop.updateMovie = _m_updateMovie.updateMovie
