"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/diskfun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated.separableApprox._class import separableApprox as separableApprox

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class diskfun(separableApprox):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.idxPlus = ml.ml_empty()
        obj.idxMinus = ml.ml_empty()
        obj.nonZeroPoles = 0

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'diskfun'):
            return getattr(_arg0_cls, 'diskfun')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(f: Any, *_varargin: Any) -> Any:
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 0)) or ml.ml_bool(ml.isempty(ml.ml_cell_get(varargin, 1))))):
            f = ml.ml_setfield(f, 'domain', ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, 0, 1))
            return f
        f = ml.ml_dispatch('constructor', f, *(varargin[0] if varargin else ()))
        return f

# --- Bound standalone @ClassName/*.m methods ---
from . import BMCsvd as _m_BMCsvd
diskfun.BMCsvd = _m_BMCsvd.BMCsvd
from . import abs as _m_abs
diskfun.abs = _m_abs.abs
from . import biharm as _m_biharm
diskfun.biharm = _m_biharm.biharm
from . import biharmonic as _m_biharmonic
diskfun.biharmonic = _m_biharmonic.biharmonic
from . import cart2pol as _m_cart2pol
diskfun.cart2pol = _m_cart2pol.cart2pol
from . import cdr as _m_cdr
diskfun.cdr = _m_cdr.cdr
from . import chebcoeffs2 as _m_chebcoeffs2
diskfun.chebcoeffs2 = _m_chebcoeffs2.chebcoeffs2
from . import chol as _m_chol
diskfun.chol = _m_chol.chol
from . import circshift as _m_circshift
diskfun.circshift = _m_circshift.circshift
from . import coeffs2 as _m_coeffs2
diskfun.coeffs2 = _m_coeffs2.coeffs2
from . import coeffs2diskfun as _m_coeffs2diskfun
diskfun.coeffs2diskfun = staticmethod(_m_coeffs2diskfun.coeffs2diskfun)
from . import coeffs2vals as _m_coeffs2vals
diskfun.coeffs2vals = staticmethod(_m_coeffs2vals.coeffs2vals)
from . import combine as _m_combine
diskfun.combine = _m_combine.combine
from . import complex as _m_complex
diskfun.complex = _m_complex.complex
from . import compose as _m_compose
diskfun.compose = _m_compose.compose
from . import conj as _m_conj
diskfun.conj = _m_conj.conj
from . import constructor as _m_constructor
diskfun.constructor = _m_constructor.constructor
from . import cos as _m_cos
diskfun.cos = _m_cos.cos
from . import cosh as _m_cosh
diskfun.cosh = _m_cosh.cosh
from . import cumprod as _m_cumprod
diskfun.cumprod = _m_cumprod.cumprod
from . import cumsum as _m_cumsum
diskfun.cumsum = _m_cumsum.cumsum
from . import cumsum2 as _m_cumsum2
diskfun.cumsum2 = _m_cumsum2.cumsum2
from . import curl as _m_curl
diskfun.curl = _m_curl.curl
from . import diag as _m_diag
diskfun.diag = _m_diag.diag
from . import diff as _m_diff
diskfun.diff = _m_diff.diff
from . import diffx as _m_diffx
diskfun.diffx = _m_diffx.diffx
from . import diffy as _m_diffy
diskfun.diffy = _m_diffy.diffy
from . import domainarea as _m_domainarea
diskfun.domainarea = _m_domainarea.domainarea
from . import exp as _m_exp
diskfun.exp = _m_exp.exp
from . import extractPole as _m_extractPole
diskfun.extractPole = _m_extractPole.extractPole
from . import feval as _m_feval
diskfun.feval = _m_feval.feval
from . import fevalm as _m_fevalm
diskfun.fevalm = _m_fevalm.fevalm
from . import flipdim as _m_flipdim
diskfun.flipdim = _m_flipdim.flipdim
from . import fliplr as _m_fliplr
diskfun.fliplr = _m_fliplr.fliplr
from . import flipud as _m_flipud
diskfun.flipud = _m_flipud.flipud
from . import flipxy as _m_flipxy
diskfun.flipxy = _m_flipxy.flipxy
from . import get as _m_get
diskfun.get = _m_get.get
from . import grad as _m_grad
diskfun.grad = _m_grad.grad
from . import gradient as _m_gradient
diskfun.gradient = _m_gradient.gradient
from . import harmonic as _m_harmonic
diskfun.harmonic = staticmethod(_m_harmonic.harmonic)
from . import helmholtz as _m_helmholtz
diskfun.helmholtz = staticmethod(_m_helmholtz.helmholtz)
from . import horzcat as _m_horzcat
diskfun.horzcat = _m_horzcat.horzcat
from . import imag as _m_imag
diskfun.imag = _m_imag.imag
from . import integral as _m_integral
diskfun.integral = _m_integral.integral
from . import integral2 as _m_integral2
diskfun.integral2 = _m_integral2.integral2
from . import isempty as _m_isempty
diskfun.isempty = _m_isempty.isempty
from . import isequal as _m_isequal
diskfun.isequal = _m_isequal.isequal
from . import isreal as _m_isreal
diskfun.isreal = _m_isreal.isreal
from . import iszero as _m_iszero
diskfun.iszero = _m_iszero.iszero
from . import lap as _m_lap
diskfun.lap = _m_lap.lap
from . import laplacian as _m_laplacian
diskfun.laplacian = _m_laplacian.laplacian
from . import ldivide as _m_ldivide
diskfun.ldivide = _m_ldivide.ldivide
from . import length as _m_length
diskfun.length = _m_length.length
from . import log as _m_log
diskfun.log = _m_log.log
from . import lu as _m_lu
diskfun.lu = _m_lu.lu
from . import max as _m_max
diskfun.max = _m_max.max
from . import max2 as _m_max2
diskfun.max2 = _m_max2.max2
from . import mean as _m_mean
diskfun.mean = _m_mean.mean
from . import mean2 as _m_mean2
diskfun.mean2 = _m_mean2.mean2
from . import median as _m_median
diskfun.median = _m_median.median
from . import min as _m_min
diskfun.min = _m_min.min
from . import min2 as _m_min2
diskfun.min2 = _m_min2.min2
from . import minandmax2 as _m_minandmax2
diskfun.minandmax2 = _m_minandmax2.minandmax2
from . import minandmax2est as _m_minandmax2est
diskfun.minandmax2est = _m_minandmax2est.minandmax2est
from . import minus as _m_minus
diskfun.minus = _m_minus.minus
from . import mldivide as _m_mldivide
diskfun.mldivide = _m_mldivide.mldivide
from . import mrdivide as _m_mrdivide
diskfun.mrdivide = _m_mrdivide.mrdivide
from . import mtimes as _m_mtimes
diskfun.mtimes = _m_mtimes.mtimes
from . import norm as _m_norm
diskfun.norm = _m_norm.norm
from . import normalizePivots as _m_normalizePivots
diskfun.normalizePivots = _m_normalizePivots.normalizePivots
from . import normalizeRowsAndCols as _m_normalizeRowsAndCols
diskfun.normalizeRowsAndCols = _m_normalizeRowsAndCols.normalizeRowsAndCols
from . import partition as _m_partition
diskfun.partition = _m_partition.partition
from . import pivotplot as _m_pivotplot
diskfun.pivotplot = _m_pivotplot.pivotplot
from . import pivots as _m_pivots
diskfun.pivots = _m_pivots.pivots
from . import plus as _m_plus
diskfun.plus = _m_plus.plus
from . import poisson as _m_poisson
diskfun.poisson = staticmethod(_m_poisson.poisson)
from . import pol2cartf as _m_pol2cartf
diskfun.pol2cartf = staticmethod(_m_pol2cartf.pol2cartf)
from . import power as _m_power
diskfun.power = _m_power.power
from . import prod as _m_prod
diskfun.prod = _m_prod.prod
from . import projectOntoBMCII as _m_projectOntoBMCII
diskfun.projectOntoBMCII = _m_projectOntoBMCII.projectOntoBMCII
from . import qr as _m_qr
diskfun.qr = _m_qr.qr
from . import quad2d as _m_quad2d
diskfun.quad2d = _m_quad2d.quad2d
from . import rank as _m_rank
diskfun.rank = _m_rank.rank
from . import rdivide as _m_rdivide
diskfun.rdivide = _m_rdivide.rdivide
from . import real as _m_real
diskfun.real = _m_real.real
from . import restrict as _m_restrict
diskfun.restrict = _m_restrict.restrict
from . import roots as _m_roots
diskfun.roots = _m_roots.roots
from . import rotate as _m_rotate
diskfun.rotate = _m_rotate.rotate
from . import sample as _m_sample
diskfun.sample = _m_sample.sample
from . import sampleTest as _m_sampleTest
diskfun.sampleTest = _m_sampleTest.sampleTest
from . import simplify as _m_simplify
diskfun.simplify = _m_simplify.simplify
from . import sin as _m_sin
diskfun.sin = _m_sin.sin
from . import singleSignTest as _m_singleSignTest
diskfun.singleSignTest = _m_singleSignTest.singleSignTest
from . import sinh as _m_sinh
diskfun.sinh = _m_sinh.sinh
from . import size as _m_size
diskfun.size = _m_size.size
from . import sqrt as _m_sqrt
diskfun.sqrt = _m_sqrt.sqrt
from . import squeeze as _m_squeeze
diskfun.squeeze = _m_squeeze.squeeze
from . import std as _m_std
diskfun.std = _m_std.std
from . import std2 as _m_std2
diskfun.std2 = _m_std2.std2
from . import subsref as _m_subsref
diskfun.subsref = _m_subsref.subsref
from . import sum as _m_sum
diskfun.sum = _m_sum.sum
from . import sum2 as _m_sum2
diskfun.sum2 = _m_sum2.sum2
from . import svd as _m_svd
diskfun.svd = _m_svd.svd
from . import tan as _m_tan
diskfun.tan = _m_tan.tan
from . import tand as _m_tand
diskfun.tand = _m_tand.tand
from . import tanh as _m_tanh
diskfun.tanh = _m_tanh.tanh
from . import times as _m_times
diskfun.times = _m_times.times
from . import trace as _m_trace
diskfun.trace = _m_trace.trace
from . import transpose as _m_transpose
diskfun.transpose = _m_transpose.transpose
from . import uminus as _m_uminus
diskfun.uminus = _m_uminus.uminus
from . import uplus as _m_uplus
diskfun.uplus = _m_uplus.uplus
from . import vals2coeffs as _m_vals2coeffs
diskfun.vals2coeffs = staticmethod(_m_vals2coeffs.vals2coeffs)
from . import vertcat as _m_vertcat
diskfun.vertcat = _m_vertcat.vertcat
from . import vscale as _m_vscale
diskfun.vscale = _m_vscale.vscale

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return diskfun.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return diskfun.plus(other, self)
diskfun.__add__ = _dunder_add
diskfun.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return diskfun.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return diskfun.minus(other, self)
diskfun.__sub__ = _dunder_sub
diskfun.__rsub__ = _dunder_rsub
diskfun.__neg__ = lambda self: diskfun.uminus(self)
diskfun.__pos__ = lambda self: diskfun.uplus(self)
def _dunder_mul(self: Any, other: Any) -> Any:
    if isinstance(other, diskfun):
        return diskfun.times(self, other)
    return diskfun.mtimes(self, other)
def _dunder_rmul(self: Any, other: Any) -> Any:
    return diskfun.mtimes(other, self)
diskfun.__mul__ = _dunder_mul
diskfun.__rmul__ = _dunder_rmul
diskfun.__matmul__ = lambda self, other: diskfun.mtimes(self, other)
def _dunder_truediv(self: Any, other: Any) -> Any:
    if isinstance(other, diskfun):
        return diskfun.rdivide(self, other)
    return diskfun.mrdivide(self, other)
def _dunder_rtruediv(self: Any, other: Any) -> Any:
    return diskfun.rdivide(other, self)
diskfun.__truediv__ = _dunder_truediv
diskfun.__rtruediv__ = _dunder_rtruediv
diskfun.__mldivide__ = lambda self, other: diskfun.mldivide(self, other)
diskfun.__pow__ = lambda self, other: diskfun.power(self, other)
diskfun.__rpow__ = lambda self, other: diskfun.power(other, self)
diskfun.__call__ = lambda self, *args: diskfun.feval(self, *args)
diskfun.__len__ = lambda self: int(ml.ml_scalar(diskfun.length(self)))
