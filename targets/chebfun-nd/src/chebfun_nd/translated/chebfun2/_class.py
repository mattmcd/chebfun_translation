"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/chebfun2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated.separableApprox._class import separableApprox as separableApprox

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class chebfun2(separableApprox):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'chebfun2'):
            return getattr(_arg0_cls, 'chebfun2')(*args)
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
chebfun2.abs = _m_abs.abs
from . import biharm as _m_biharm
chebfun2.biharm = _m_biharm.biharm
from . import biharmonic as _m_biharmonic
chebfun2.biharmonic = _m_biharmonic.biharmonic
from . import cdr as _m_cdr
chebfun2.cdr = _m_cdr.cdr
from . import chebcoeffs2 as _m_chebcoeffs2
chebfun2.chebcoeffs2 = _m_chebcoeffs2.chebcoeffs2
from . import chebpolyplot as _m_chebpolyplot
chebfun2.chebpolyplot = _m_chebpolyplot.chebpolyplot
from . import chebpolyplot2 as _m_chebpolyplot2
chebfun2.chebpolyplot2 = _m_chebpolyplot2.chebpolyplot2
from . import chebpolyval2 as _m_chebpolyval2
chebfun2.chebpolyval2 = _m_chebpolyval2.chebpolyval2
from . import chebpts2 as _m_chebpts2
chebfun2.chebpts2 = staticmethod(_m_chebpts2.chebpts2)
from . import chol as _m_chol
chebfun2.chol = _m_chol.chol
from . import coeffs2 as _m_coeffs2
chebfun2.coeffs2 = _m_coeffs2.coeffs2
from . import coeffs2vals as _m_coeffs2vals
chebfun2.coeffs2vals = staticmethod(_m_coeffs2vals.coeffs2vals)
from . import complex as _m_complex
chebfun2.complex = _m_complex.complex
from . import compose as _m_compose
chebfun2.compose = _m_compose.compose
from . import conj as _m_conj
chebfun2.conj = _m_conj.conj
from . import constructor as _m_constructor
chebfun2.constructor = _m_constructor.constructor
from . import cos as _m_cos
chebfun2.cos = _m_cos.cos
from . import cosh as _m_cosh
chebfun2.cosh = _m_cosh.cosh
from . import ctranspose as _m_ctranspose
chebfun2.ctranspose = _m_ctranspose.ctranspose
from . import cumprod as _m_cumprod
chebfun2.cumprod = _m_cumprod.cumprod
from . import cumsum as _m_cumsum
chebfun2.cumsum = _m_cumsum.cumsum
from . import cumsum2 as _m_cumsum2
chebfun2.cumsum2 = _m_cumsum2.cumsum2
from . import dblquad as _m_dblquad
chebfun2.dblquad = _m_dblquad.dblquad
from . import diag as _m_diag
chebfun2.diag = _m_diag.diag
from . import diff as _m_diff
chebfun2.diff = _m_diff.diff
from . import diffx as _m_diffx
chebfun2.diffx = _m_diffx.diffx
from . import diffy as _m_diffy
chebfun2.diffy = _m_diffy.diffy
from . import discriminant as _m_discriminant
chebfun2.discriminant = _m_discriminant.discriminant
from . import domainCheck as _m_domainCheck
chebfun2.domainCheck = _m_domainCheck.domainCheck
from . import domainarea as _m_domainarea
chebfun2.domainarea = _m_domainarea.domainarea
from . import eig as _m_eig
chebfun2.eig = _m_eig.eig
from . import ellipsoid as _m_ellipsoid
chebfun2.ellipsoid = _m_ellipsoid.ellipsoid
from . import exp as _m_exp
chebfun2.exp = _m_exp.exp
from . import explain as _m_explain
chebfun2.explain = _m_explain.explain
from . import feval as _m_feval
chebfun2.feval = _m_feval.feval
from . import fevalm as _m_fevalm
chebfun2.fevalm = _m_fevalm.fevalm
from . import flipdim as _m_flipdim
chebfun2.flipdim = _m_flipdim.flipdim
from . import fliplr as _m_fliplr
chebfun2.fliplr = _m_fliplr.fliplr
from . import flipud as _m_flipud
chebfun2.flipud = _m_flipud.flipud
from . import fred as _m_fred
chebfun2.fred = _m_fred.fred
from . import get as _m_get
chebfun2.get = _m_get.get
from . import grad as _m_grad
chebfun2.grad = _m_grad.grad
from . import gradient as _m_gradient
chebfun2.gradient = _m_gradient.gradient
from . import horzcat as _m_horzcat
chebfun2.horzcat = _m_horzcat.horzcat
from . import imag as _m_imag
chebfun2.imag = _m_imag.imag
from . import integral as _m_integral
chebfun2.integral = _m_integral.integral
from . import integral2 as _m_integral2
chebfun2.integral2 = _m_integral2.integral2
from . import isPeriodicTech as _m_isPeriodicTech
chebfun2.isPeriodicTech = _m_isPeriodicTech.isPeriodicTech
from . import isempty as _m_isempty
chebfun2.isempty = _m_isempty.isempty
from . import isequal as _m_isequal
chebfun2.isequal = _m_isequal.isequal
from . import isreal as _m_isreal
chebfun2.isreal = _m_isreal.isreal
from . import iszero as _m_iszero
chebfun2.iszero = _m_iszero.iszero
from . import jacobian as _m_jacobian
chebfun2.jacobian = _m_jacobian.jacobian
from . import lap as _m_lap
chebfun2.lap = _m_lap.lap
from . import laplacian as _m_laplacian
chebfun2.laplacian = _m_laplacian.laplacian
from . import ldivide as _m_ldivide
chebfun2.ldivide = _m_ldivide.ldivide
from . import length as _m_length
chebfun2.length = _m_length.length
from . import log as _m_log
chebfun2.log = _m_log.log
from . import lu as _m_lu
chebfun2.lu = _m_lu.lu
from . import max as _m_max
chebfun2.max = _m_max.max
from . import max2 as _m_max2
chebfun2.max2 = _m_max2.max2
from . import mean as _m_mean
chebfun2.mean = _m_mean.mean
from . import mean2 as _m_mean2
chebfun2.mean2 = _m_mean2.mean2
from . import median as _m_median
chebfun2.median = _m_median.median
from . import min as _m_min
chebfun2.min = _m_min.min
from . import min2 as _m_min2
chebfun2.min2 = _m_min2.min2
from . import minandmax2 as _m_minandmax2
chebfun2.minandmax2 = _m_minandmax2.minandmax2
from . import minandmax2est as _m_minandmax2est
chebfun2.minandmax2est = _m_minandmax2est.minandmax2est
from . import minus as _m_minus
chebfun2.minus = _m_minus.minus
from . import mldivide as _m_mldivide
chebfun2.mldivide = _m_mldivide.mldivide
from . import mrdivide as _m_mrdivide
chebfun2.mrdivide = _m_mrdivide.mrdivide
from . import mtimes as _m_mtimes
chebfun2.mtimes = _m_mtimes.mtimes
from . import norm as _m_norm
chebfun2.norm = _m_norm.norm
from . import normalizePivots as _m_normalizePivots
chebfun2.normalizePivots = _m_normalizePivots.normalizePivots
from . import normalizeRowsAndCols as _m_normalizeRowsAndCols
chebfun2.normalizeRowsAndCols = _m_normalizeRowsAndCols.normalizeRowsAndCols
from . import outerProduct as _m_outerProduct
chebfun2.outerProduct = staticmethod(_m_outerProduct.outerProduct)
from . import paduaVals2coeffs as _m_paduaVals2coeffs
chebfun2.paduaVals2coeffs = staticmethod(_m_paduaVals2coeffs.paduaVals2coeffs)
from . import pivotplot as _m_pivotplot
chebfun2.pivotplot = _m_pivotplot.pivotplot
from . import pivots as _m_pivots
chebfun2.pivots = _m_pivots.pivots
from . import plus as _m_plus
chebfun2.plus = _m_plus.plus
from . import poisson as _m_poisson
chebfun2.poisson = staticmethod(_m_poisson.poisson)
from . import pol2cart as _m_pol2cart
chebfun2.pol2cart = _m_pol2cart.pol2cart
from . import poldec as _m_poldec
chebfun2.poldec = _m_poldec.poldec
from . import potential as _m_potential
chebfun2.potential = _m_potential.potential
from . import power as _m_power
chebfun2.power = _m_power.power
from . import prod as _m_prod
chebfun2.prod = _m_prod.prod
from . import qr as _m_qr
chebfun2.qr = _m_qr.qr
from . import quad2d as _m_quad2d
chebfun2.quad2d = _m_quad2d.quad2d
from . import rank as _m_rank
chebfun2.rank = _m_rank.rank
from . import rdivide as _m_rdivide
chebfun2.rdivide = _m_rdivide.rdivide
from . import real as _m_real
chebfun2.real = _m_real.real
from . import restrict as _m_restrict
chebfun2.restrict = _m_restrict.restrict
from . import roots as _m_roots
chebfun2.roots = _m_roots.roots
from . import sample as _m_sample
chebfun2.sample = _m_sample.sample
from . import sampleTest as _m_sampleTest
chebfun2.sampleTest = _m_sampleTest.sampleTest
from . import simplify as _m_simplify
chebfun2.simplify = _m_simplify.simplify
from . import sin as _m_sin
chebfun2.sin = _m_sin.sin
from . import singleSignTest as _m_singleSignTest
chebfun2.singleSignTest = _m_singleSignTest.singleSignTest
from . import sinh as _m_sinh
chebfun2.sinh = _m_sinh.sinh
from . import size as _m_size
chebfun2.size = _m_size.size
from . import sph2cart as _m_sph2cart
chebfun2.sph2cart = _m_sph2cart.sph2cart
from . import sphere as _m_sphere
chebfun2.sphere = _m_sphere.sphere
from . import sqrt as _m_sqrt
chebfun2.sqrt = _m_sqrt.sqrt
from . import squeeze as _m_squeeze
chebfun2.squeeze = _m_squeeze.squeeze
from . import std as _m_std
chebfun2.std = _m_std.std
from . import std2 as _m_std2
chebfun2.std2 = _m_std2.std2
from . import subsref as _m_subsref
chebfun2.subsref = _m_subsref.subsref
from . import sum as _m_sum
chebfun2.sum = _m_sum.sum
from . import sum2 as _m_sum2
chebfun2.sum2 = _m_sum2.sum2
from . import sumdisk as _m_sumdisk
chebfun2.sumdisk = _m_sumdisk.sumdisk
from . import svd as _m_svd
chebfun2.svd = _m_svd.svd
from . import tan as _m_tan
chebfun2.tan = _m_tan.tan
from . import tand as _m_tand
chebfun2.tand = _m_tand.tand
from . import tanh as _m_tanh
chebfun2.tanh = _m_tanh.tanh
from . import times as _m_times
chebfun2.times = _m_times.times
from . import trace as _m_trace
chebfun2.trace = _m_trace.trace
from . import transpose as _m_transpose
chebfun2.transpose = _m_transpose.transpose
from . import uminus as _m_uminus
chebfun2.uminus = _m_uminus.uminus
from . import uplus as _m_uplus
chebfun2.uplus = _m_uplus.uplus
from . import vals2coeffs as _m_vals2coeffs
chebfun2.vals2coeffs = staticmethod(_m_vals2coeffs.vals2coeffs)
from . import vertcat as _m_vertcat
chebfun2.vertcat = _m_vertcat.vertcat
from . import volt as _m_volt
chebfun2.volt = _m_volt.volt
from . import vscale as _m_vscale
chebfun2.vscale = _m_vscale.vscale

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return chebfun2.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return chebfun2.plus(other, self)
chebfun2.__add__ = _dunder_add
chebfun2.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return chebfun2.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return chebfun2.minus(other, self)
chebfun2.__sub__ = _dunder_sub
chebfun2.__rsub__ = _dunder_rsub
chebfun2.__neg__ = lambda self: chebfun2.uminus(self)
chebfun2.__pos__ = lambda self: chebfun2.uplus(self)
def _dunder_mul(self: Any, other: Any) -> Any:
    if isinstance(other, chebfun2):
        return chebfun2.times(self, other)
    return chebfun2.mtimes(self, other)
def _dunder_rmul(self: Any, other: Any) -> Any:
    return chebfun2.mtimes(other, self)
chebfun2.__mul__ = _dunder_mul
chebfun2.__rmul__ = _dunder_rmul
chebfun2.__matmul__ = lambda self, other: chebfun2.mtimes(self, other)
def _dunder_truediv(self: Any, other: Any) -> Any:
    if isinstance(other, chebfun2):
        return chebfun2.rdivide(self, other)
    return chebfun2.mrdivide(self, other)
def _dunder_rtruediv(self: Any, other: Any) -> Any:
    return chebfun2.rdivide(other, self)
chebfun2.__truediv__ = _dunder_truediv
chebfun2.__rtruediv__ = _dunder_rtruediv
chebfun2.__mldivide__ = lambda self, other: chebfun2.mldivide(self, other)
chebfun2.__pow__ = lambda self, other: chebfun2.power(self, other)
chebfun2.__rpow__ = lambda self, other: chebfun2.power(other, self)
chebfun2.__call__ = lambda self, *args: chebfun2.feval(self, *args)
chebfun2.__len__ = lambda self: int(ml.ml_scalar(chebfun2.length(self)))
