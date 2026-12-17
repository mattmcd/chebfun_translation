"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/chebop.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class chebop(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.domain = ml.ml_empty()
        obj.op = ml.ml_empty()
        obj.opShow = ml.ml_empty()
        obj.lbc = ml.ml_empty()
        obj.lbcShow = ml.ml_empty()
        obj.rbc = ml.ml_empty()
        obj.rbcShow = ml.ml_empty()
        obj.bc = ml.ml_empty()
        obj.bcShow = ml.ml_empty()
        obj.init = ml.ml_empty()
        obj.numVars = ml.ml_empty()
        obj.vectorize = ml.ml_empty()
        obj.maxnorm = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'chebop'):
            return getattr(_arg0_cls, 'chebop')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(N: Any, op: Any = _UNSET, dom: Any = _UNSET, lbcIn: Any = _UNSET, rbcIn: Any = _UNSET, init: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (op, dom, lbcIn, rbcIn, init) if _a is not _UNSET])
        p = cheboppref()
        N = ml.ml_setfield(N, 'vectorize', ml.ml_getfield(p, 'vectorize'))
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            return N
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            if ml.ml_bool(ml.ml_not(ml.isnumeric(op))):
                dom = ml.ml_getfield(p, 'domain')
            else:
                dom = op
                op = ml.ml_empty()
        elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
            if ml.ml_bool(ml.isnumeric(op)):
                dom = ml.ml_horzcat(op, dom)
                op = ml.ml_empty()
            elif ml.ml_bool(ml.ml_lt(ml.length(dom), 2)):
                ml.error('CHEBFUN:CHEBOP:setDomain:length', 'Domain input argument only contains one element.')
        if ml.ml_bool(ml.ischar(op)):
            anF = stringParser.str2anon(op, 'bvp', 'de')
            op = ml.eval(anF)
        N = ml.ml_setfield(N, 'op', op)
        ml.assert_((ml.ml_bool(ml.ml_eq(ml.size(dom, 1), 1)) and ml.ml_bool(ml.ml_gt(ml.size(dom, 2), 1))), 'CHEBOP:CHEBOP:domain', ml.ml_horzcat('The vector specifying the domain of a CHEBOP\\n', 'should be a row vector of length greater than 1.'))
        N = ml.ml_setfield(N, 'domain', dom)
        if ml.ml_bool(ml.ml_eq(_nargin, 3)):
            N = ml.ml_setfield(N, 'bc', lbcIn)
        elif ml.ml_bool(ml.ml_eq(_nargin, 4)):
            if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(rbcIn, 'function_handle')) or ml.ml_bool(ml.ischar(rbcIn)))) or ml.ml_bool(ml.isnumeric(rbcIn)))):
                N = ml.ml_setfield(N, 'lbc', lbcIn)
                N = ml.ml_setfield(N, 'rbc', rbcIn)
            else:
                N = ml.ml_setfield(N, 'bc', lbcIn)
                N = ml.ml_setfield(N, 'init', rbcIn)
        elif ml.ml_bool(ml.ml_ge(_nargin, 4)):
            N = ml.ml_setfield(N, 'lbc', lbcIn)
            N = ml.ml_setfield(N, 'rbc', rbcIn)
            N = ml.ml_setfield(N, 'init', init)
        return N

    def getFunArgs(N: Any) -> Any:
        funArgs = ml.ml_empty()
        if ml.ml_bool(ml.isempty(ml.ml_getfield(N, 'op'))):
            funArgs = ''
            return funArgs
        funString = ml.func2str(ml.ml_getfield(N, 'op'))
        firstRightParLoc = ml.min(ml.strfind(funString, ')'))
        funArgs = ml.ml_get(funString, ml.ml_colon(3, ml.ml_sub(firstRightParLoc, 1)))
        return funArgs

    def set_domain(N: Any, val: Any = _UNSET) -> Any:
        if N is not _UNSET:
            N = ml.ml_copy(N)
        ml.assert_((ml.ml_bool(ml.ml_eq(ml.size(val, 1), 1)) and ml.ml_bool(ml.ml_gt(ml.size(val, 2), 1))), 'CHEBOP:SET:domain', ml.ml_horzcat('The vector specifying the domain of a CHEBOP\\n', 'should be a row vector of length greater than 1.'))
        N = ml.ml_setfield(N, 'domain', ml.ml_ctranspose(ml.ml_get(val, ml.ML_COLON)))
        return N

    def set_lbc(N: Any, val: Any = _UNSET) -> Any:
        if N is not _UNSET:
            N = ml.ml_copy(N)
        N = ml.ml_setfield(N, 'lbc', ml.ml_dispatch('parseBC', N, val, 'lrbc'))
        N = ml.ml_setfield(N, 'lbcShow', val)
        if ml.ml_bool(ml.strcmp(ml.ml_getfield(N, 'bc'), 'periodic')):
            N = ml.ml_setfield(N, 'bc', ml.ml_empty())
        return N

    def set_rbc(N: Any, val: Any = _UNSET) -> Any:
        if N is not _UNSET:
            N = ml.ml_copy(N)
        N = ml.ml_setfield(N, 'rbc', ml.ml_dispatch('parseBC', N, val, 'lrbc'))
        N = ml.ml_setfield(N, 'rbcShow', val)
        if ml.ml_bool(ml.strcmp(ml.ml_getfield(N, 'bc'), 'periodic')):
            N = ml.ml_setfield(N, 'bc', ml.ml_empty())
        return N

    def set_bc(N: Any, val: Any = _UNSET) -> Any:
        if N is not _UNSET:
            N = ml.ml_copy(N)
        if ml.ml_bool(ml.isstruct(val)):
            if ml.ml_bool(ml.isfield(val, 'left')):
                N = ml.ml_setfield(N, 'lbc', ml.ml_dispatch('parseBC', N, ml.ml_getfield(val, 'left'), 'lrbc'))
            if ml.ml_bool(ml.isfield(val, 'right')):
                N = ml.ml_setfield(N, 'rbc', ml.ml_dispatch('parseBC', N, ml.ml_getfield(val, 'right'), 'lrbc'))
            if ml.ml_bool(ml.isfield(val, 'other')):
                N = ml.ml_setfield(N, 'bc', ml.ml_dispatch('parseBC', N, ml.ml_getfield(val, 'other'), 'bc'))
                N = ml.ml_setfield(N, 'bcShow', val)
        elif ml.ml_bool(ml.strcmpi(val, 'periodic')):
            N = ml.ml_setfield(N, 'lbc', ml.ml_empty())
            N = ml.ml_setfield(N, 'rbc', ml.ml_empty())
            N = ml.ml_setfield(N, 'bc', 'periodic')
            N = ml.ml_setfield(N, 'bcShow', val)
        elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ischar(val)) or ml.ml_bool(ml.isstruct(val)))) or ml.ml_bool(ml.isnumeric(val)))):
            N = ml.ml_setfield(N, 'bc', ml.ml_empty())
            N = ml.ml_setfield(N, 'bcShow', ml.ml_empty())
            if ml.ml_bool(ml.ml_not(ml.isempty(val))):
                result = ml.ml_dispatch('parseBC', N, val, 'bc')
                N = ml.ml_setfield(N, 'lbc', result)
                N = ml.ml_setfield(N, 'lbcShow', val)
                N = ml.ml_setfield(N, 'rbc', result)
                N = ml.ml_setfield(N, 'rbcShow', val)
        else:
            N = ml.ml_setfield(N, 'bc', ml.ml_dispatch('parseBC', N, val, 'bc'))
            N = ml.ml_setfield(N, 'bcShow', val)
        return N

    def set_op(N: Any, val: Any = _UNSET) -> Any:
        if N is not _UNSET:
            N = ml.ml_copy(N)
        if ml.ml_bool(ml.isempty(val)):
            N = ml.ml_setfield(N, 'op', val)
        elif ml.ml_bool(ml.isa(val, 'function_handle')):
            if ml.ml_bool((ml.ml_bool(ml.ml_getfield(N, 'vectorize')) and ml.ml_bool(ml.ml_not(ml.strcmp(ml.func2str(val), ml.vectorize(val)))))):
                val = N.vectorizeOp(val)
            N = ml.ml_setfield(N, 'op', val)
        elif ml.ml_bool(ml.iscell(val)):
            ml.error('CHEBFUN:CHEBOP:setOp:type', ml.ml_horzcat('Specifying differential equation as a cell of ', 'anonymous \\nfunctions is no longer supported. Please ', 'use the syntax \\n   N.op = @(x,u,v) [diff(u,2) + v; ', '...]\\ninstead of \\n   N.op = {@(x,u,v) diff(u) + v; ', '@{x,u,v) ...}'))
        else:
            ml.error('CHEBFUN:CHEBOP:setOp:type', 'Unknown type of argument for .op field of a chebop.')
        return N

    def set_init(N: Any, val: Any = _UNSET) -> Any:
        if N is not _UNSET:
            N = ml.ml_copy(N)
        if ml.ml_bool((ml.ml_bool(ml.isa(val, 'chebfun')) and ml.ml_bool(ml.ml_gt(ml.size(val, 2), 1)))):
            val = chebmatrix(ml.ml_transpose(ml.mat2cell(val)))
            ml.warning('CHEBFUN:CHEBOP:setInit:vertcat', ml.ml_horzcat('Passing a horizontally concatenated initial guess is ', 'deprecated, and might not be supported in future ', 'versions of Chebfun. Please use vertical concatenation ', 'for initial guesses.'))
        N = ml.ml_setfield(N, 'init', val)
        return N

    def isempty(N: Any) -> Any:
        out = ml.ml_empty()
        out = (ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isempty(ml.ml_getfield(N, 'domain'))) and ml.ml_bool(ml.isempty(ml.ml_getfield(N, 'op'))))) and ml.ml_bool(ml.isempty(ml.ml_getfield(N, 'lbc'))))) and ml.ml_bool(ml.isempty(ml.ml_getfield(N, 'rbc'))))) and ml.ml_bool(ml.isempty(ml.ml_getfield(N, 'bc'))))) and ml.ml_bool(ml.isempty(ml.ml_getfield(N, 'init'))))
        return out

    def hasbc(N: Any) -> Any:
        out = ml.ml_empty()
        out = (ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'rbc')))) or ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'bc')))))) or ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'init')))))
        return out

# --- Bound standalone @ClassName/*.m methods ---
from . import adjoint as _m_adjoint
chebop.adjoint = _m_adjoint.adjoint
from . import and_ as _m_and_
chebop.and_ = _m_and_.and_
from . import clearPeriodicBCs as _m_clearPeriodicBCs
chebop.clearPeriodicBCs = _m_clearPeriodicBCs.clearPeriodicBCs
from . import ctranspose as _m_ctranspose
chebop.ctranspose = _m_ctranspose.ctranspose
from . import dampingErrorBased as _m_dampingErrorBased
chebop.dampingErrorBased = _m_dampingErrorBased.dampingErrorBased
from . import deflate as _m_deflate
chebop.deflate = _m_deflate.deflate
from . import determineDiscretization as _m_determineDiscretization
chebop.determineDiscretization = _m_determineDiscretization.determineDiscretization
from . import displayIVPinfo as _m_displayIVPinfo
chebop.displayIVPinfo = staticmethod(_m_displayIVPinfo.displayIVPinfo)
from . import displayInfo as _m_displayInfo
chebop.displayInfo = staticmethod(_m_displayInfo.displayInfo)
from . import displayInfoExactInitial as _m_displayInfoExactInitial
chebop.displayInfoExactInitial = staticmethod(_m_displayInfoExactInitial.displayInfoExactInitial)
from . import displayInfoFinal as _m_displayInfoFinal
chebop.displayInfoFinal = staticmethod(_m_displayInfoFinal.displayInfoFinal)
from . import displayInfoInit as _m_displayInfoInit
chebop.displayInfoInit = staticmethod(_m_displayInfoInit.displayInfoInit)
from . import displayInfoIter as _m_displayInfoIter
chebop.displayInfoIter = staticmethod(_m_displayInfoIter.displayInfoIter)
from . import displayInfoLinear as _m_displayInfoLinear
chebop.displayInfoLinear = staticmethod(_m_displayInfoLinear.displayInfoLinear)
from . import eig as _m_eig
chebop.eig = _m_eig.eig
from . import eigs as _m_eigs
chebop.eigs = _m_eigs.eigs
from . import expm as _m_expm
chebop.expm = _m_expm.expm
from . import eye as _m_eye
chebop.eye = _m_eye.eye
from . import feval as _m_feval
chebop.feval = _m_feval.feval
from . import followpath as _m_followpath
chebop.followpath = _m_followpath.followpath
from . import getBCType as _m_getBCType
chebop.getBCType = _m_getBCType.getBCType
from . import gmres as _m_gmres
chebop.gmres = _m_gmres.gmres
from . import islinear as _m_islinear
chebop.islinear = _m_islinear.islinear
from . import linearize as _m_linearize
chebop.linearize = _m_linearize.linearize
from . import linop as _m_linop
chebop.linop = _m_linop.linop
from . import matrix as _m_matrix
chebop.matrix = _m_matrix.matrix
from . import minres as _m_minres
chebop.minres = _m_minres.minres
from . import minus as _m_minus
chebop.minus = _m_minus.minus
from . import mldivide as _m_mldivide
chebop.mldivide = _m_mldivide.mldivide
from . import mrdivide as _m_mrdivide
chebop.mrdivide = _m_mrdivide.mrdivide
from . import mtimes as _m_mtimes
chebop.mtimes = _m_mtimes.mtimes
from . import nargin as _m_nargin
chebop.nargin = _m_nargin.nargin
from . import newtonBVP as _m_newtonBVP
chebop.newtonBVP = _m_newtonBVP.newtonBVP
from . import null as _m_null
chebop.null = _m_null.null
from . import numVars as _m_numVars
chebop.numVars = _m_numVars.numVars
from . import parseBC as _m_parseBC
chebop.parseBC = _m_parseBC.parseBC
from . import pcg as _m_pcg
chebop.pcg = _m_pcg.pcg
from . import plus as _m_plus
chebop.plus = _m_plus.plus
from . import polyeigs as _m_polyeigs
chebop.polyeigs = _m_polyeigs.polyeigs
from . import rdivide as _m_rdivide
chebop.rdivide = _m_rdivide.rdivide
from . import solvebvp as _m_solvebvp
chebop.solvebvp = _m_solvebvp.solvebvp
from . import solvebvpLinear as _m_solvebvpLinear
chebop.solvebvpLinear = staticmethod(_m_solvebvpLinear.solvebvpLinear)
from . import solvebvpNonlinear as _m_solvebvpNonlinear
chebop.solvebvpNonlinear = _m_solvebvpNonlinear.solvebvpNonlinear
from . import solveivp as _m_solveivp
chebop.solveivp = _m_solveivp.solveivp
from . import subsref as _m_subsref
chebop.subsref = _m_subsref.subsref
from . import svds as _m_svds
chebop.svds = _m_svds.svds
from . import tangentBVP as _m_tangentBVP
chebop.tangentBVP = _m_tangentBVP.tangentBVP
from . import times as _m_times
chebop.times = _m_times.times
from . import uminus as _m_uminus
chebop.uminus = _m_uminus.uminus
from . import uplus as _m_uplus
chebop.uplus = _m_uplus.uplus
from . import vectorizeOp as _m_vectorizeOp
chebop.vectorizeOp = staticmethod(_m_vectorizeOp.vectorizeOp)
from . import wronskian as _m_wronskian
chebop.wronskian = _m_wronskian.wronskian

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return chebop.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return chebop.plus(other, self)
chebop.__add__ = _dunder_add
chebop.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return chebop.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return chebop.minus(other, self)
chebop.__sub__ = _dunder_sub
chebop.__rsub__ = _dunder_rsub
chebop.__neg__ = lambda self: chebop.uminus(self)
chebop.__pos__ = lambda self: chebop.uplus(self)
def _dunder_mul(self: Any, other: Any) -> Any:
    if isinstance(other, chebop):
        return chebop.times(self, other)
    return chebop.mtimes(self, other)
def _dunder_rmul(self: Any, other: Any) -> Any:
    return chebop.mtimes(other, self)
chebop.__mul__ = _dunder_mul
chebop.__rmul__ = _dunder_rmul
chebop.__matmul__ = lambda self, other: chebop.mtimes(self, other)
def _dunder_truediv(self: Any, other: Any) -> Any:
    if isinstance(other, chebop):
        return chebop.rdivide(self, other)
    return chebop.mrdivide(self, other)
def _dunder_rtruediv(self: Any, other: Any) -> Any:
    return chebop.rdivide(other, self)
chebop.__truediv__ = _dunder_truediv
chebop.__rtruediv__ = _dunder_rtruediv
chebop.__mldivide__ = lambda self, other: chebop.mldivide(self, other)
chebop.__call__ = lambda self, *args: chebop.feval(self, *args)
