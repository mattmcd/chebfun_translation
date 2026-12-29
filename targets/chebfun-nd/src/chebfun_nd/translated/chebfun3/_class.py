"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/chebfun3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class chebfun3(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.cols = ml.ml_empty()
        obj.rows = ml.ml_empty()
        obj.tubes = ml.ml_empty()
        obj.core = ml.ml_empty()
        obj.domain = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'chebfun3'):
            return getattr(_arg0_cls, 'chebfun3')(*args)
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
from . import abs as _m_abs
chebfun3.abs = _m_abs.abs
from . import biharm as _m_biharm
chebfun3.biharm = _m_biharm.biharm
from . import biharmonic as _m_biharmonic
chebfun3.biharmonic = _m_biharmonic.biharmonic
from . import chebcoeffs3 as _m_chebcoeffs3
chebfun3.chebcoeffs3 = _m_chebcoeffs3.chebcoeffs3
from . import chebfun3classic as _m_chebfun3classic
chebfun3.chebfun3classic = staticmethod(_m_chebfun3classic.chebfun3classic)
from . import chebfun3double as _m_chebfun3double
chebfun3.chebfun3double = staticmethod(_m_chebfun3double.chebfun3double)
from . import chebfun3f as _m_chebfun3f
chebfun3.chebfun3f = staticmethod(_m_chebfun3f.chebfun3f)
from . import chebpolyval3 as _m_chebpolyval3
chebfun3.chebpolyval3 = _m_chebpolyval3.chebpolyval3
from . import coeffs2vals as _m_coeffs2vals
chebfun3.coeffs2vals = staticmethod(_m_coeffs2vals.coeffs2vals)
from . import coeffs3 as _m_coeffs3
chebfun3.coeffs3 = _m_coeffs3.coeffs3
from . import complex as _m_complex
chebfun3.complex = _m_complex.complex
from . import compose as _m_compose
chebfun3.compose = _m_compose.compose
from . import conj as _m_conj
chebfun3.conj = _m_conj.conj
from . import constructor as _m_constructor
chebfun3.constructor = _m_constructor.constructor
from . import cos as _m_cos
chebfun3.cos = _m_cos.cos
from . import cosh as _m_cosh
chebfun3.cosh = _m_cosh.cosh
from . import cumsum as _m_cumsum
chebfun3.cumsum = _m_cumsum.cumsum
from . import cumsum2 as _m_cumsum2
chebfun3.cumsum2 = _m_cumsum2.cumsum2
from . import cumsum3 as _m_cumsum3
chebfun3.cumsum3 = _m_cumsum3.cumsum3
from . import diff as _m_diff
chebfun3.diff = _m_diff.diff
from . import diffx as _m_diffx
chebfun3.diffx = _m_diffx.diffx
from . import diffy as _m_diffy
chebfun3.diffy = _m_diffy.diffy
from . import diffz as _m_diffz
chebfun3.diffz = _m_diffz.diffz
from . import discreteHOSVD as _m_discreteHOSVD
chebfun3.discreteHOSVD = staticmethod(_m_discreteHOSVD.discreteHOSVD)
from . import domainCheck as _m_domainCheck
chebfun3.domainCheck = _m_domainCheck.domainCheck
from . import domainvolume as _m_domainvolume
chebfun3.domainvolume = _m_domainvolume.domainvolume
from . import exp as _m_exp
chebfun3.exp = _m_exp.exp
from . import feval as _m_feval
chebfun3.feval = _m_feval.feval
from . import fevalt as _m_fevalt
chebfun3.fevalt = _m_fevalt.fevalt
from . import fold as _m_fold
chebfun3.fold = staticmethod(_m_fold.fold)
from . import get as _m_get
chebfun3.get = _m_get.get
from . import grad as _m_grad
chebfun3.grad = _m_grad.grad
from . import gradient as _m_gradient
chebfun3.gradient = _m_gradient.gradient
from . import hosvd as _m_hosvd
chebfun3.hosvd = _m_hosvd.hosvd
from . import imag as _m_imag
chebfun3.imag = _m_imag.imag
from . import integral as _m_integral
chebfun3.integral = _m_integral.integral
from . import integral2 as _m_integral2
chebfun3.integral2 = _m_integral2.integral2
from . import integral3 as _m_integral3
chebfun3.integral3 = _m_integral3.integral3
from . import isPeriodicTech as _m_isPeriodicTech
chebfun3.isPeriodicTech = _m_isPeriodicTech.isPeriodicTech
from . import isempty as _m_isempty
chebfun3.isempty = _m_isempty.isempty
from . import isequal as _m_isequal
chebfun3.isequal = _m_isequal.isequal
from . import isreal as _m_isreal
chebfun3.isreal = _m_isreal.isreal
from . import iszero as _m_iszero
chebfun3.iszero = _m_iszero.iszero
from . import jacobian as _m_jacobian
chebfun3.jacobian = _m_jacobian.jacobian
from . import lap as _m_lap
chebfun3.lap = _m_lap.lap
from . import laplacian as _m_laplacian
chebfun3.laplacian = _m_laplacian.laplacian
from . import ldivide as _m_ldivide
chebfun3.ldivide = _m_ldivide.ldivide
from . import length as _m_length
chebfun3.length = _m_length.length
from . import log as _m_log
chebfun3.log = _m_log.log
from . import max as _m_max
chebfun3.max = _m_max.max
from . import max2 as _m_max2
chebfun3.max2 = _m_max2.max2
from . import max3 as _m_max3
chebfun3.max3 = _m_max3.max3
from . import mean as _m_mean
chebfun3.mean = _m_mean.mean
from . import mean2 as _m_mean2
chebfun3.mean2 = _m_mean2.mean2
from . import mean3 as _m_mean3
chebfun3.mean3 = _m_mean3.mean3
from . import min as _m_min
chebfun3.min = _m_min.min
from . import min2 as _m_min2
chebfun3.min2 = _m_min2.min2
from . import min3 as _m_min3
chebfun3.min3 = _m_min3.min3
from . import minandmax3 as _m_minandmax3
chebfun3.minandmax3 = _m_minandmax3.minandmax3
from . import minandmax3est as _m_minandmax3est
chebfun3.minandmax3est = _m_minandmax3est.minandmax3est
from . import minus as _m_minus
chebfun3.minus = _m_minus.minus
from . import mldivide as _m_mldivide
chebfun3.mldivide = _m_mldivide.mldivide
from . import mrdivide as _m_mrdivide
chebfun3.mrdivide = _m_mrdivide.mrdivide
from . import mtimes as _m_mtimes
chebfun3.mtimes = _m_mtimes.mtimes
from . import myind2sub as _m_myind2sub
chebfun3.myind2sub = staticmethod(_m_myind2sub.myind2sub)
from . import ndf as _m_ndf
chebfun3.ndf = _m_ndf.ndf
from . import norm as _m_norm
chebfun3.norm = _m_norm.norm
from . import normal as _m_normal
chebfun3.normal = _m_normal.normal
from . import outerProd as _m_outerProd
chebfun3.outerProd = staticmethod(_m_outerProd.outerProd)
from . import permute as _m_permute
chebfun3.permute = _m_permute.permute
from . import plus as _m_plus
chebfun3.plus = _m_plus.plus
from . import power as _m_power
chebfun3.power = _m_power.power
from . import rank as _m_rank
chebfun3.rank = _m_rank.rank
from . import rdivide as _m_rdivide
chebfun3.rdivide = _m_rdivide.rdivide
from . import real as _m_real
chebfun3.real = _m_real.real
from . import restrict as _m_restrict
chebfun3.restrict = _m_restrict.restrict
from . import root as _m_root
chebfun3.root = _m_root.root
from . import sample as _m_sample
chebfun3.sample = _m_sample.sample
from . import simplify as _m_simplify
chebfun3.simplify = _m_simplify.simplify
from . import sin as _m_sin
chebfun3.sin = _m_sin.sin
from . import sinh as _m_sinh
chebfun3.sinh = _m_sinh.sinh
from . import size as _m_size
chebfun3.size = _m_size.size
from . import sqrt as _m_sqrt
chebfun3.sqrt = _m_sqrt.sqrt
from . import squeeze as _m_squeeze
chebfun3.squeeze = _m_squeeze.squeeze
from . import std as _m_std
chebfun3.std = _m_std.std
from . import std2 as _m_std2
chebfun3.std2 = _m_std2.std2
from . import std3 as _m_std3
chebfun3.std3 = _m_std3.std3
from . import subsref as _m_subsref
chebfun3.subsref = _m_subsref.subsref
from . import sum as _m_sum
chebfun3.sum = _m_sum.sum
from . import sum2 as _m_sum2
chebfun3.sum2 = _m_sum2.sum2
from . import sum3 as _m_sum3
chebfun3.sum3 = _m_sum3.sum3
from . import tan as _m_tan
chebfun3.tan = _m_tan.tan
from . import tand as _m_tand
chebfun3.tand = _m_tand.tand
from . import tanh as _m_tanh
chebfun3.tanh = _m_tanh.tanh
from . import times as _m_times
chebfun3.times = _m_times.times
from . import tucker as _m_tucker
chebfun3.tucker = _m_tucker.tucker
from . import txm as _m_txm
chebfun3.txm = staticmethod(_m_txm.txm)
from . import uminus as _m_uminus
chebfun3.uminus = _m_uminus.uminus
from . import unfold as _m_unfold
chebfun3.unfold = staticmethod(_m_unfold.unfold)
from . import uplus as _m_uplus
chebfun3.uplus = _m_uplus.uplus
from . import vals2coeffs as _m_vals2coeffs
chebfun3.vals2coeffs = staticmethod(_m_vals2coeffs.vals2coeffs)
from . import vertcat as _m_vertcat
chebfun3.vertcat = _m_vertcat.vertcat
from . import vscale as _m_vscale
chebfun3.vscale = _m_vscale.vscale

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return chebfun3.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return chebfun3.plus(other, self)
chebfun3.__add__ = _dunder_add
chebfun3.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return chebfun3.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return chebfun3.minus(other, self)
chebfun3.__sub__ = _dunder_sub
chebfun3.__rsub__ = _dunder_rsub
chebfun3.__neg__ = lambda self: chebfun3.uminus(self)
chebfun3.__pos__ = lambda self: chebfun3.uplus(self)
def _dunder_mul(self: Any, other: Any) -> Any:
    if isinstance(other, chebfun3):
        return chebfun3.times(self, other)
    return chebfun3.mtimes(self, other)
def _dunder_rmul(self: Any, other: Any) -> Any:
    return chebfun3.mtimes(other, self)
chebfun3.__mul__ = _dunder_mul
chebfun3.__rmul__ = _dunder_rmul
chebfun3.__matmul__ = lambda self, other: chebfun3.mtimes(self, other)
def _dunder_truediv(self: Any, other: Any) -> Any:
    if isinstance(other, chebfun3):
        return chebfun3.rdivide(self, other)
    return chebfun3.mrdivide(self, other)
def _dunder_rtruediv(self: Any, other: Any) -> Any:
    return chebfun3.rdivide(other, self)
chebfun3.__truediv__ = _dunder_truediv
chebfun3.__rtruediv__ = _dunder_rtruediv
chebfun3.__mldivide__ = lambda self, other: chebfun3.mldivide(self, other)
chebfun3.__pow__ = lambda self, other: chebfun3.power(self, other)
chebfun3.__rpow__ = lambda self, other: chebfun3.power(other, self)
chebfun3.__call__ = lambda self, *args: chebfun3.feval(self, *args)
chebfun3.__len__ = lambda self: int(ml.ml_scalar(chebfun3.length(self)))
