"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/chebop2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
adchebfun2 = LazySymbol('chebfun_nd.translated.adchebfun2._class', 'adchebfun2')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class chebop2(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.domain = ml.ml_empty()
        obj.op = ml.ml_empty()
        obj.ubc = ml.ml_empty()
        obj.lbc = ml.ml_empty()
        obj.rbc = ml.ml_empty()
        obj.dbc = ml.ml_empty()
        obj.dim = ml.ml_empty()
        obj.scale = ml.ml_empty()
        obj.coeffs = ml.ml_empty()
        obj.rhs = ml.ml_empty()
        obj.xorder = 0
        obj.yorder = 0
        obj.U = ml.ml_empty()
        obj.S = ml.ml_empty()
        obj.V = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'chebop2'):
            return getattr(_arg0_cls, 'chebop2')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(N: Any, *_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        A = ml.ml_empty()
        pref = chebfunpref()
        tol = ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps')
        if ml.ml_bool(ml.isempty(varargin)):
            return N
        if ml.ml_bool(ml.ml_gt(ml.numel(varargin), 1)):
            ends = ml.ml_cell_get(varargin, 2)
            if ml.ml_bool(ml.ml_eq(ml.length(ends), 4)):
                if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.diff(ml.ml_get(ends, ml.ml_colon(1, 2))), 0)) and ml.ml_bool(ml.ml_gt(ml.diff(ml.ml_get(ends, ml.ml_colon(3, 4))), 0)))):
                    dom = ends
                else:
                    ml.error('CHEBFUN:CHEBOP2:chebop2:emptyDomain', 'Empty domain.')
            else:
                ml.error('CHEBFUN:CHEBOP2:chebop2:badDomain', 'Argument should be a domain given by four doubles.')
        else:
            if ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 1), 'function_handle')):
                rect1 = ml.ml_horzcat(ml.ml_neg(1), 1)
                rect2 = ml.ml_horzcat(ml.ml_neg(1), 1)
                dom = ml.ml_horzcat(rect1, rect2)
            elif ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 1), 'double')):
                N = chebop2(ml.ml_anon((lambda u: u), '@(u)u'), ml.ml_cell_get(varargin, 1))
                return N
            else:
                ml.error('CHEBFUN:CHEBOP2:chebop2:badArg', 'First argument is not an operator or domain.')
        if ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 1), 'function_handle')):
            fh = ml.ml_cell_get(varargin, 1)
            if ml.ml_bool(ml.ml_eq(ml.nargin(fh), 1)):
                x = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'), dom)
                RHS = ml.ml_get(fh, ml.ml_mtimes(0, x))
                if ml.ml_bool(ml.ml_gt(ml.norm(RHS), 0)):
                    fh = (lambda RHS=RHS, fh=fh: ml.ml_anon((lambda u: ml.ml_sub(ml.ml_get(fh, u), RHS)), '@(u)fh(u)-RHS'))()
                    N = ml.ml_setfield(N, 'rhs', ml.ml_neg(RHS))
                else:
                    N = ml.ml_setfield(N, 'rhs', 0)
                u = adchebfun2(chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(x, y)), '@(x,y)x.*y'), dom))
                v = ml.ml_get(fh, u)
                try:
                    A = ml.ml_transpose(ml.cell2mat(ml.ml_getfield(v, 'jacobian')))
                except Exception:
                    A = ml.ml_getfield(v, 'jacobian')
            elif ml.ml_bool(ml.ml_eq(ml.nargin(fh), 2)):
                ml.error('CHEBFUN:CHEBOP2:chebop2:badOp1', 'Did you intend to have @(x,y,u)?')
            elif ml.ml_bool(ml.ml_eq(ml.nargin(fh), 3)):
                u = adchebfun2(chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(x, y)), '@(x,y)x.*y'), dom))
                x = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'), dom)
                y = chebfun2(ml.ml_anon((lambda x, y: y), '@(x,y)y'), dom)
                RHS = ml.ml_get(fh, x, y, ml.ml_mtimes(0, x))
                if ml.ml_bool(ml.ml_gt(ml.norm(RHS), 0)):
                    fh = (lambda RHS=RHS, fh=fh: ml.ml_anon((lambda x, y, u: ml.ml_sub(ml.ml_get(fh, x, y, u), RHS)), '@(x,y,u)fh(x,y,u)-RHS'))()
                    N = ml.ml_setfield(N, 'rhs', ml.ml_neg(RHS))
                else:
                    N = ml.ml_setfield(N, 'rhs', 0)
                v = ml.ml_get(fh, x, y, u)
                A = ml.ml_getfield(v, 'jacobian')
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebop2.separableFormat, A, ml.size(A, 2), ml.size(A, 1), dom)
                cellU = _out_0
                matS = _out_1
                cellV = _out_2
                N = ml.ml_setfield(N, 'U', cellU)
                N = ml.ml_setfield(N, 'S', matS)
                N = ml.ml_setfield(N, 'V', cellV)
            else:
                ml.error('CHEBFUN:CHEBOP2:chebop2:badOp2', 'Operator should be @(u) or @(x,y,u).')
        else:
            ml.error('CHEBFUN:CHEBOP2:chebop2:badOp3', 'First argument should be an operator')
        if ml.ml_bool(ml.iscell(A)):
            for jj in ml.ml_iter(ml.size(A, 1)):
                for kk in ml.ml_iter(ml.size(A, 2)):
                    if ml.ml_bool((ml.ml_bool(ml.isa(ml.ml_cell_get(A, jj, kk), 'double')) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_cell_get(A, jj, kk)), ml.ml_mtimes(10, tol))))):
                        A = ml.ml_cell_set(A, 0, jj, kk)
        else:
            A = ml.ml_set_cow(A, 0, ml.ml_lt(ml.abs(A), ml.ml_mtimes(10, tol)))
        N = ml.ml_setfield(N, 'domain', dom)
        N = ml.ml_setfield(N, 'op', fh)
        N = ml.ml_setfield(N, 'coeffs', A)
        if ml.ml_bool(ml.iscell(A)):
            xdifforder = ml.ml_sub(ml.size(A, 2), 1)
            ydifforder = ml.ml_sub(ml.size(A, 1), 1)
        elif ml.ml_bool(ml.ml_gt(ml.min(ml.size(A)), 1)):
            xdifforder = ml.ml_sub(ml.find(ml.ml_gt(ml.sum(ml.abs(A), 2), ml.ml_mtimes(100, tol)), 1, 'last'), 1)
            ydifforder = ml.ml_sub(ml.find(ml.ml_gt(ml.sum(ml.abs(A)), ml.ml_mtimes(100, tol)), 1, 'last'), 1)
        else:
            if ml.ml_bool(ml.ml_eq(ml.size(A, 1), 1)):
                ydifforder = ml.ml_sub(ml.length(A), 1)
                xdifforder = 0
            else:
                xdifforder = ml.ml_sub(ml.length(A), 1)
                ydifforder = 0
        N = ml.ml_setfield(N, 'xorder', xdifforder)
        N = ml.ml_setfield(N, 'yorder', ydifforder)
        ml.warning('CHEBFUN:CHEBOP2:chebop2:experimental', ml.ml_horzcat('CHEBOP2 is a new experimental feature.\\n', 'It has not been tested to the same extent as other', 'parts of the software.'))
        ml.warning('off', 'CHEBFUN:CHEBOP2:chebop2:experimental')
        return N

# --- Bound standalone @ClassName/*.m methods ---
from . import adi as _m_adi
chebop2.adi = staticmethod(_m_adi.adi)
from . import adiShifts as _m_adiShifts
chebop2.adiShifts = staticmethod(_m_adiShifts.adiShifts)
from . import bartelsStewart as _m_bartelsStewart
chebop2.bartelsStewart = staticmethod(_m_bartelsStewart.bartelsStewart)
from . import checkBC as _m_checkBC
chebop2.checkBC = staticmethod(_m_checkBC.checkBC)
from . import constructBC as _m_constructBC
chebop2.constructBC = staticmethod(_m_constructBC.constructBC)
from . import createBC as _m_createBC
chebop2.createBC = staticmethod(_m_createBC.createBC)
from . import denseSolve as _m_denseSolve
chebop2.denseSolve = staticmethod(_m_denseSolve.denseSolve)
from . import discretize as _m_discretize
chebop2.discretize = staticmethod(_m_discretize.discretize)
from . import fadi as _m_fadi
chebop2.fadi = staticmethod(_m_fadi.fadi)
from . import get as _m_get
chebop2.get = _m_get.get
from . import laplace as _m_laplace
chebop2.laplace = _m_laplace.laplace
from . import minus as _m_minus
chebop2.minus = _m_minus.minus
from . import mldivide as _m_mldivide
chebop2.mldivide = _m_mldivide.mldivide
from . import mtimes as _m_mtimes
chebop2.mtimes = _m_mtimes.mtimes
from . import plus as _m_plus
chebop2.plus = _m_plus.plus
from . import rank as _m_rank
chebop2.rank = _m_rank.rank
from . import recoverCoeffs as _m_recoverCoeffs
chebop2.recoverCoeffs = staticmethod(_m_recoverCoeffs.recoverCoeffs)
from . import separableFormat as _m_separableFormat
chebop2.separableFormat = staticmethod(_m_separableFormat.separableFormat)
from . import set as _m_set
chebop2.set = _m_set.set
from . import setupLaplace as _m_setupLaplace
chebop2.setupLaplace = staticmethod(_m_setupLaplace.setupLaplace)
from . import solvepde as _m_solvepde
chebop2.solvepde = _m_solvepde.solvepde
from . import subsasgn as _m_subsasgn
chebop2.subsasgn = _m_subsasgn.subsasgn
from . import subsref as _m_subsref
chebop2.subsref = _m_subsref.subsref
from . import truncate as _m_truncate
chebop2.truncate = staticmethod(_m_truncate.truncate)
from . import uminus as _m_uminus
chebop2.uminus = _m_uminus.uminus
from . import uplus as _m_uplus
chebop2.uplus = _m_uplus.uplus

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return chebop2.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return chebop2.plus(other, self)
chebop2.__add__ = _dunder_add
chebop2.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return chebop2.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return chebop2.minus(other, self)
chebop2.__sub__ = _dunder_sub
chebop2.__rsub__ = _dunder_rsub
chebop2.__neg__ = lambda self: chebop2.uminus(self)
chebop2.__pos__ = lambda self: chebop2.uplus(self)
chebop2.__mul__ = lambda self, other: chebop2.mtimes(self, other)
chebop2.__rmul__ = lambda self, other: chebop2.mtimes(other, self)
chebop2.__matmul__ = lambda self, other: chebop2.mtimes(self, other)
chebop2.__mldivide__ = lambda self, other: chebop2.mldivide(self, other)
