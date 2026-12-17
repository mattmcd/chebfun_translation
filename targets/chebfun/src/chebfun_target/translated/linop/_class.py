"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@linop/linop.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated.chebmatrix._class import chebmatrix as chebmatrix
from chebfun_target.translated._lazy import LazySymbol
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
functionalBlock = LazySymbol('chebfun_target.translated.functionalBlock._class', 'functionalBlock')
linopConstraint = LazySymbol('chebfun_target.translated.linopConstraint._class', 'linopConstraint')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class linop(chebmatrix):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.constraint = linopConstraint()
        obj.continuity = linopConstraint()
        obj.hasGivenJumpsAt = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'linop'):
            return getattr(_arg0_cls, 'linop')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(L: Any, M: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (M,) if _a is not _UNSET])
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            M = 0
        L = chebmatrix._matlab_ctor(L, M)
        return L

    def addGivenJumpAt(L: Any, location: Any = _UNSET) -> Any:
        if L is not _UNSET:
            L = ml.ml_copy(L)
        L = ml.ml_setfield(L, 'hasGivenJumpsAt', ml.union(ml.ml_getfield(L, 'hasGivenJumpsAt'), location))
        return L

    @staticmethod
    def primitiveOperators(domain: Any = _UNSET) -> Any:
        _nargout = ml.nargout()
        with ml.nargout_context(1):
            _nargin = len([_a for _a in (domain,) if _a is not _UNSET])
            Z = ml.ml_empty()
            I = ml.ml_empty()
            D = ml.ml_empty()
            C = ml.ml_empty()
            M = ml.ml_empty()
            if ml.ml_bool(ml.ml_eq(_nargin, 0)):
                domain = ml.ml_horzcat(ml.ml_neg(1), 1)
            Z = operatorBlock.zeros(domain)
            I = operatorBlock.eye(domain)
            D = operatorBlock.diff(domain, 1)
            C = operatorBlock.cumsum(domain, 1)
            M = (lambda f: operatorBlock.mult(f))
            return ml.ml_return_n(_nargout, Z, I, D, C, M)

    @staticmethod
    def primitiveFunctionals(domain: Any = _UNSET) -> Any:
        _nargout = ml.nargout()
        with ml.nargout_context(1):
            _nargin = len([_a for _a in (domain,) if _a is not _UNSET])
            zr = ml.ml_empty()
            ev = ml.ml_empty()
            su = ml.ml_empty()
            dt = ml.ml_empty()
            if ml.ml_bool(ml.ml_eq(_nargin, 0)):
                domain = ml.ml_horzcat(ml.ml_neg(1), 1)
            zr = functionalBlock.zero(domain)
            ev = functionalBlock.eval(domain)
            su = functionalBlock.sum(domain)
            dt = (lambda f: functionalBlock.inner(f))
            return ml.ml_return_n(_nargout, zr, ev, su, dt)

# --- Bound standalone @ClassName/*.m methods ---
from . import addConstraint as _m_addConstraint
linop.addConstraint = _m_addConstraint.addConstraint
from . import addContinuity as _m_addContinuity
linop.addContinuity = _m_addContinuity.addContinuity
from . import addbc as _m_addbc
linop.addbc = _m_addbc.addbc
from . import cat as _m_cat
linop.cat = _m_cat.cat
from . import deriveContinuity as _m_deriveContinuity
linop.deriveContinuity = _m_deriveContinuity.deriveContinuity
from . import eigs as _m_eigs
linop.eigs = _m_eigs.eigs
from . import expm as _m_expm
linop.expm = _m_expm.expm
from . import feval as _m_feval
linop.feval = _m_feval.feval
from . import fitBCs as _m_fitBCs
linop.fitBCs = _m_fitBCs.fitBCs
from . import getProjOrder as _m_getProjOrder
linop.getProjOrder = _m_getProjOrder.getProjOrder
from . import gmres as _m_gmres
linop.gmres = _m_gmres.gmres
from . import horzcat as _m_horzcat
linop.horzcat = _m_horzcat.horzcat
from . import linopAdjoint as _m_linopAdjoint
linop.linopAdjoint = _m_linopAdjoint.linopAdjoint
from . import linsolve as _m_linsolve
linop.linsolve = _m_linsolve.linsolve
from . import mldivide as _m_mldivide
linop.mldivide = _m_mldivide.mldivide
from . import mpower as _m_mpower
linop.mpower = _m_mpower.mpower
from . import null as _m_null
linop.null = _m_null.null
from . import polyeigs as _m_polyeigs
linop.polyeigs = _m_polyeigs.polyeigs
from . import subsref as _m_subsref
linop.subsref = _m_subsref.subsref
from . import svds as _m_svds
linop.svds = _m_svds.svds
from . import vertcat as _m_vertcat
linop.vertcat = _m_vertcat.vertcat
from . import wronskian as _m_wronskian
linop.wronskian = _m_wronskian.wronskian

# --- Auto-wired Python operator dunders ---
linop.__mldivide__ = lambda self, other: linop.mldivide(self, other)
linop.__pow__ = lambda self, other: linop.mpower(self, other)
linop.__rpow__ = lambda self, other: linop.mpower(other, self)
linop.__call__ = lambda self, *args: linop.feval(self, *args)
