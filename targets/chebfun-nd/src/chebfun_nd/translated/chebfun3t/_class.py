"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3t/chebfun3t.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class chebfun3t(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.coeffs = ml.ml_empty()
        obj.vscale = ml.ml_empty()
        obj.domain = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'chebfun3t'):
            return getattr(_arg0_cls, 'chebfun3t')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(f: Any, *_varargin: Any) -> Any:
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 0)) or ml.ml_bool(ml.isempty(ml.ml_cell_get(varargin, 1))))):
            return f
        f = ml.ml_dispatch('constructor', f, *(varargin[0] if varargin else ()))
        return f

# --- Bound standalone @ClassName/*.m methods ---
from . import coeffs2vals as _m_coeffs2vals
chebfun3t.coeffs2vals = staticmethod(_m_coeffs2vals.coeffs2vals)
from . import constructor as _m_constructor
chebfun3t.constructor = _m_constructor.constructor
from . import cos as _m_cos
chebfun3t.cos = _m_cos.cos
from . import cosh as _m_cosh
chebfun3t.cosh = _m_cosh.cosh
from . import domainCheck as _m_domainCheck
chebfun3t.domainCheck = _m_domainCheck.domainCheck
from . import exp as _m_exp
chebfun3t.exp = _m_exp.exp
from . import feval as _m_feval
chebfun3t.feval = _m_feval.feval
from . import fold as _m_fold
chebfun3t.fold = staticmethod(_m_fold.fold)
from . import get as _m_get
chebfun3t.get = _m_get.get
from . import isempty as _m_isempty
chebfun3t.isempty = _m_isempty.isempty
from . import ldivide as _m_ldivide
chebfun3t.ldivide = _m_ldivide.ldivide
from . import length as _m_length
chebfun3t.length = _m_length.length
from . import minus as _m_minus
chebfun3t.minus = _m_minus.minus
from . import mldivide as _m_mldivide
chebfun3t.mldivide = _m_mldivide.mldivide
from . import mtimes as _m_mtimes
chebfun3t.mtimes = _m_mtimes.mtimes
from . import ndf as _m_ndf
chebfun3t.ndf = _m_ndf.ndf
from . import norm as _m_norm
chebfun3t.norm = _m_norm.norm
from . import plus as _m_plus
chebfun3t.plus = _m_plus.plus
from . import power as _m_power
chebfun3t.power = _m_power.power
from . import rdivide as _m_rdivide
chebfun3t.rdivide = _m_rdivide.rdivide
from . import sampleTest as _m_sampleTest
chebfun3t.sampleTest = _m_sampleTest.sampleTest
from . import sin as _m_sin
chebfun3t.sin = _m_sin.sin
from . import sinh as _m_sinh
chebfun3t.sinh = _m_sinh.sinh
from . import subsref as _m_subsref
chebfun3t.subsref = _m_subsref.subsref
from . import sum3 as _m_sum3
chebfun3t.sum3 = _m_sum3.sum3
from . import tan as _m_tan
chebfun3t.tan = _m_tan.tan
from . import tand as _m_tand
chebfun3t.tand = _m_tand.tand
from . import tanh as _m_tanh
chebfun3t.tanh = _m_tanh.tanh
from . import times as _m_times
chebfun3t.times = _m_times.times
from . import txm as _m_txm
chebfun3t.txm = staticmethod(_m_txm.txm)
from . import uminus as _m_uminus
chebfun3t.uminus = _m_uminus.uminus
from . import unfold as _m_unfold
chebfun3t.unfold = staticmethod(_m_unfold.unfold)
from . import vals2coeffs as _m_vals2coeffs
chebfun3t.vals2coeffs = staticmethod(_m_vals2coeffs.vals2coeffs)
from . import vertscale as _m_vertscale
chebfun3t.vertscale = _m_vertscale.vertscale

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return chebfun3t.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return chebfun3t.plus(other, self)
chebfun3t.__add__ = _dunder_add
chebfun3t.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return chebfun3t.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return chebfun3t.minus(other, self)
chebfun3t.__sub__ = _dunder_sub
chebfun3t.__rsub__ = _dunder_rsub
chebfun3t.__neg__ = lambda self: chebfun3t.uminus(self)
def _dunder_mul(self: Any, other: Any) -> Any:
    if isinstance(other, chebfun3t):
        return chebfun3t.times(self, other)
    return chebfun3t.mtimes(self, other)
def _dunder_rmul(self: Any, other: Any) -> Any:
    return chebfun3t.mtimes(other, self)
chebfun3t.__mul__ = _dunder_mul
chebfun3t.__rmul__ = _dunder_rmul
chebfun3t.__matmul__ = lambda self, other: chebfun3t.mtimes(self, other)
def _dunder_truediv(self: Any, other: Any) -> Any:
    return chebfun3t.rdivide(self, other)
def _dunder_rtruediv(self: Any, other: Any) -> Any:
    return chebfun3t.rdivide(other, self)
chebfun3t.__truediv__ = _dunder_truediv
chebfun3t.__rtruediv__ = _dunder_rtruediv
chebfun3t.__mldivide__ = lambda self, other: chebfun3t.mldivide(self, other)
chebfun3t.__pow__ = lambda self, other: chebfun3t.power(self, other)
chebfun3t.__rpow__ = lambda self, other: chebfun3t.power(other, self)
chebfun3t.__call__ = lambda self, *args: chebfun3t.feval(self, *args)
chebfun3t.__len__ = lambda self: int(ml.ml_scalar(chebfun3t.length(self)))
