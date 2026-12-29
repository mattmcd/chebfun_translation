"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/ballfun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class ballfun(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.coeffs = ml.ml_empty()
        obj.isReal = ml.ml_empty()
        obj.domain = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'ballfun'):
            return getattr(_arg0_cls, 'ballfun')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(f: Any, *_varargin: Any) -> Any:
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 0)) or ml.ml_bool(ml.isempty(ml.ml_cell_get(varargin, 1))))):
            f = ml.ml_setfield(f, 'coeffs', ml.ml_empty())
            f = ml.ml_setfield(f, 'isReal', ml.ml_empty())
            f = ml.ml_setfield(f, 'domain', ml.ml_empty())
        else:
            f = ml.ml_dispatch('constructor', f, *(varargin[0] if varargin else ()))
        return f

# --- Bound standalone @ClassName/*.m methods ---
from . import abs as _m_abs
ballfun.abs = _m_abs.abs
from . import coeffs2vals as _m_coeffs2vals
ballfun.coeffs2vals = staticmethod(_m_coeffs2vals.coeffs2vals)
from . import coeffs3 as _m_coeffs3
ballfun.coeffs3 = _m_coeffs3.coeffs3
from . import compose as _m_compose
ballfun.compose = _m_compose.compose
from . import conj as _m_conj
ballfun.conj = _m_conj.conj
from . import constructor as _m_constructor
ballfun.constructor = _m_constructor.constructor
from . import cos as _m_cos
ballfun.cos = _m_cos.cos
from . import cosh as _m_cosh
ballfun.cosh = _m_cosh.cosh
from . import diff as _m_diff
ballfun.diff = _m_diff.diff
from . import diskfun as _m_diskfun
ballfun.diskfun = _m_diskfun.diskfun
from . import exp as _m_exp
ballfun.exp = _m_exp.exp
from . import feval as _m_feval
ballfun.feval = _m_feval.feval
from . import fevalm as _m_fevalm
ballfun.fevalm = _m_fevalm.fevalm
from . import get as _m_get
ballfun.get = _m_get.get
from . import grad as _m_grad
ballfun.grad = _m_grad.grad
from . import gradient as _m_gradient
ballfun.gradient = _m_gradient.gradient
from . import helmholtz as _m_helmholtz
ballfun.helmholtz = _m_helmholtz.helmholtz
from . import imag as _m_imag
ballfun.imag = _m_imag.imag
from . import integral as _m_integral
ballfun.integral = _m_integral.integral
from . import isempty as _m_isempty
ballfun.isempty = _m_isempty.isempty
from . import isequal as _m_isequal
ballfun.isequal = _m_isequal.isequal
from . import iszero as _m_iszero
ballfun.iszero = _m_iszero.iszero
from . import lap as _m_lap
ballfun.lap = _m_lap.lap
from . import laplacian as _m_laplacian
ballfun.laplacian = _m_laplacian.laplacian
from . import log as _m_log
ballfun.log = _m_log.log
from . import mean as _m_mean
ballfun.mean = _m_mean.mean
from . import mean2 as _m_mean2
ballfun.mean2 = _m_mean2.mean2
from . import mean3 as _m_mean3
ballfun.mean3 = _m_mean3.mean3
from . import minus as _m_minus
ballfun.minus = _m_minus.minus
from . import mrdivide as _m_mrdivide
ballfun.mrdivide = _m_mrdivide.mrdivide
from . import mtimes as _m_mtimes
ballfun.mtimes = _m_mtimes.mtimes
from . import norm as _m_norm
ballfun.norm = _m_norm.norm
from . import plus as _m_plus
ballfun.plus = _m_plus.plus
from . import poisson as _m_poisson
ballfun.poisson = _m_poisson.poisson
from . import power as _m_power
ballfun.power = _m_power.power
from . import projectOntoBMCIII as _m_projectOntoBMCIII
ballfun.projectOntoBMCIII = _m_projectOntoBMCIII.projectOntoBMCIII
from . import real as _m_real
ballfun.real = _m_real.real
from . import rotate as _m_rotate
ballfun.rotate = _m_rotate.rotate
from . import sample as _m_sample
ballfun.sample = _m_sample.sample
from . import simplify as _m_simplify
ballfun.simplify = _m_simplify.simplify
from . import sin as _m_sin
ballfun.sin = _m_sin.sin
from . import sinh as _m_sinh
ballfun.sinh = _m_sinh.sinh
from . import size as _m_size
ballfun.size = _m_size.size
from . import solharm as _m_solharm
ballfun.solharm = staticmethod(_m_solharm.solharm)
from . import spherefun as _m_spherefun
ballfun.spherefun = _m_spherefun.spherefun
from . import sqrt as _m_sqrt
ballfun.sqrt = _m_sqrt.sqrt
from . import subsref as _m_subsref
ballfun.subsref = _m_subsref.subsref
from . import sum as _m_sum
ballfun.sum = _m_sum.sum
from . import sum2 as _m_sum2
ballfun.sum2 = _m_sum2.sum2
from . import sum3 as _m_sum3
ballfun.sum3 = _m_sum3.sum3
from . import tan as _m_tan
ballfun.tan = _m_tan.tan
from . import tanh as _m_tanh
ballfun.tanh = _m_tanh.tanh
from . import times as _m_times
ballfun.times = _m_times.times
from . import uminus as _m_uminus
ballfun.uminus = _m_uminus.uminus
from . import uplus as _m_uplus
ballfun.uplus = _m_uplus.uplus
from . import vals2coeffs as _m_vals2coeffs
ballfun.vals2coeffs = staticmethod(_m_vals2coeffs.vals2coeffs)
from . import vertcat as _m_vertcat
ballfun.vertcat = _m_vertcat.vertcat
from . import vscale as _m_vscale
ballfun.vscale = _m_vscale.vscale

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return ballfun.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return ballfun.plus(other, self)
ballfun.__add__ = _dunder_add
ballfun.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return ballfun.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return ballfun.minus(other, self)
ballfun.__sub__ = _dunder_sub
ballfun.__rsub__ = _dunder_rsub
ballfun.__neg__ = lambda self: ballfun.uminus(self)
ballfun.__pos__ = lambda self: ballfun.uplus(self)
def _dunder_mul(self: Any, other: Any) -> Any:
    if isinstance(other, ballfun):
        return ballfun.times(self, other)
    return ballfun.mtimes(self, other)
def _dunder_rmul(self: Any, other: Any) -> Any:
    return ballfun.mtimes(other, self)
ballfun.__mul__ = _dunder_mul
ballfun.__rmul__ = _dunder_rmul
ballfun.__matmul__ = lambda self, other: ballfun.mtimes(self, other)
ballfun.__truediv__ = lambda self, other: ballfun.mrdivide(self, other)
ballfun.__pow__ = lambda self, other: ballfun.power(self, other)
ballfun.__rpow__ = lambda self, other: ballfun.power(other, self)
ballfun.__call__ = lambda self, *args: ballfun.feval(self, *args)
