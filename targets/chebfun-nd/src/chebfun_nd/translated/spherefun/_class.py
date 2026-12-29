"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/spherefun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated.separableApprox._class import separableApprox as separableApprox

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class spherefun(separableApprox):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.idxPlus = ml.ml_empty()
        obj.idxMinus = ml.ml_empty()
        obj.nonZeroPoles = 0

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'spherefun'):
            return getattr(_arg0_cls, 'spherefun')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(f: Any, *_varargin: Any) -> Any:
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 0)) or ml.ml_bool(ml.isempty(ml.ml_cell_get(varargin, 1))))):
            f = ml.ml_setfield(f, 'domain', ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, 0, ml.pi))
            return f
        f = ml.ml_dispatch('constructor', f, *(varargin[0] if varargin else ()))
        return f

# --- Bound standalone @ClassName/*.m methods ---
from . import BMCsvd as _m_BMCsvd
spherefun.BMCsvd = _m_BMCsvd.BMCsvd
from . import abs as _m_abs
spherefun.abs = _m_abs.abs
from . import biharm as _m_biharm
spherefun.biharm = _m_biharm.biharm
from . import biharmonic as _m_biharmonic
spherefun.biharmonic = _m_biharmonic.biharmonic
from . import cdr as _m_cdr
spherefun.cdr = _m_cdr.cdr
from . import chebcoeffs2 as _m_chebcoeffs2
spherefun.chebcoeffs2 = _m_chebcoeffs2.chebcoeffs2
from . import chol as _m_chol
spherefun.chol = _m_chol.chol
from . import coeffs2 as _m_coeffs2
spherefun.coeffs2 = _m_coeffs2.coeffs2
from . import coeffs2spherefun as _m_coeffs2spherefun
spherefun.coeffs2spherefun = staticmethod(_m_coeffs2spherefun.coeffs2spherefun)
from . import coeffs2vals as _m_coeffs2vals
spherefun.coeffs2vals = staticmethod(_m_coeffs2vals.coeffs2vals)
from . import combine as _m_combine
spherefun.combine = _m_combine.combine
from . import complex as _m_complex
spherefun.complex = _m_complex.complex
from . import compose as _m_compose
spherefun.compose = _m_compose.compose
from . import conj as _m_conj
spherefun.conj = _m_conj.conj
from . import constructor as _m_constructor
spherefun.constructor = _m_constructor.constructor
from . import cos as _m_cos
spherefun.cos = _m_cos.cos
from . import cosh as _m_cosh
spherefun.cosh = _m_cosh.cosh
from . import ctranspose as _m_ctranspose
spherefun.ctranspose = _m_ctranspose.ctranspose
from . import cumprod as _m_cumprod
spherefun.cumprod = _m_cumprod.cumprod
from . import cumsum as _m_cumsum
spherefun.cumsum = _m_cumsum.cumsum
from . import cumsum2 as _m_cumsum2
spherefun.cumsum2 = _m_cumsum2.cumsum2
from . import curl as _m_curl
spherefun.curl = _m_curl.curl
from . import dblquad as _m_dblquad
spherefun.dblquad = _m_dblquad.dblquad
from . import diag as _m_diag
spherefun.diag = _m_diag.diag
from . import diff as _m_diff
spherefun.diff = _m_diff.diff
from . import domainCheck as _m_domainCheck
spherefun.domainCheck = _m_domainCheck.domainCheck
from . import domainarea as _m_domainarea
spherefun.domainarea = _m_domainarea.domainarea
from . import exp as _m_exp
spherefun.exp = _m_exp.exp
from . import extractPole as _m_extractPole
spherefun.extractPole = _m_extractPole.extractPole
from . import fastSphereEval as _m_fastSphereEval
spherefun.fastSphereEval = _m_fastSphereEval.fastSphereEval
from . import feval as _m_feval
spherefun.feval = _m_feval.feval
from . import fevalm as _m_fevalm
spherefun.fevalm = _m_fevalm.fevalm
from . import flipdim as _m_flipdim
spherefun.flipdim = _m_flipdim.flipdim
from . import fliplr as _m_fliplr
spherefun.fliplr = _m_fliplr.fliplr
from . import flipud as _m_flipud
spherefun.flipud = _m_flipud.flipud
from . import gaussfilt as _m_gaussfilt
spherefun.gaussfilt = _m_gaussfilt.gaussfilt
from . import get as _m_get
spherefun.get = _m_get.get
from . import grad as _m_grad
spherefun.grad = _m_grad.grad
from . import gradient as _m_gradient
spherefun.gradient = _m_gradient.gradient
from . import helmholtz as _m_helmholtz
spherefun.helmholtz = staticmethod(_m_helmholtz.helmholtz)
from . import horzcat as _m_horzcat
spherefun.horzcat = _m_horzcat.horzcat
from . import imag as _m_imag
spherefun.imag = _m_imag.imag
from . import integral as _m_integral
spherefun.integral = _m_integral.integral
from . import integral2 as _m_integral2
spherefun.integral2 = _m_integral2.integral2
from . import iscolat as _m_iscolat
spherefun.iscolat = _m_iscolat.iscolat
from . import isempty as _m_isempty
spherefun.isempty = _m_isempty.isempty
from . import isequal as _m_isequal
spherefun.isequal = _m_isequal.isequal
from . import isreal as _m_isreal
spherefun.isreal = _m_isreal.isreal
from . import iszero as _m_iszero
spherefun.iszero = _m_iszero.iszero
from . import lap as _m_lap
spherefun.lap = _m_lap.lap
from . import laplacian as _m_laplacian
spherefun.laplacian = _m_laplacian.laplacian
from . import ldivide as _m_ldivide
spherefun.ldivide = _m_ldivide.ldivide
from . import length as _m_length
spherefun.length = _m_length.length
from . import log as _m_log
spherefun.log = _m_log.log
from . import lu as _m_lu
spherefun.lu = _m_lu.lu
from . import max as _m_max
spherefun.max = _m_max.max
from . import max2 as _m_max2
spherefun.max2 = _m_max2.max2
from . import mean as _m_mean
spherefun.mean = _m_mean.mean
from . import mean2 as _m_mean2
spherefun.mean2 = _m_mean2.mean2
from . import median as _m_median
spherefun.median = _m_median.median
from . import min as _m_min
spherefun.min = _m_min.min
from . import min2 as _m_min2
spherefun.min2 = _m_min2.min2
from . import minandmax2 as _m_minandmax2
spherefun.minandmax2 = _m_minandmax2.minandmax2
from . import minandmax2est as _m_minandmax2est
spherefun.minandmax2est = _m_minandmax2est.minandmax2est
from . import minus as _m_minus
spherefun.minus = _m_minus.minus
from . import mldivide as _m_mldivide
spherefun.mldivide = _m_mldivide.mldivide
from . import mrdivide as _m_mrdivide
spherefun.mrdivide = _m_mrdivide.mrdivide
from . import mtimes as _m_mtimes
spherefun.mtimes = _m_mtimes.mtimes
from . import norm as _m_norm
spherefun.norm = _m_norm.norm
from . import normalizePivots as _m_normalizePivots
spherefun.normalizePivots = _m_normalizePivots.normalizePivots
from . import normalizeRowsAndCols as _m_normalizeRowsAndCols
spherefun.normalizeRowsAndCols = _m_normalizeRowsAndCols.normalizeRowsAndCols
from . import partition as _m_partition
spherefun.partition = _m_partition.partition
from . import pivotplot as _m_pivotplot
spherefun.pivotplot = _m_pivotplot.pivotplot
from . import pivots as _m_pivots
spherefun.pivots = _m_pivots.pivots
from . import plus as _m_plus
spherefun.plus = _m_plus.plus
from . import poisson as _m_poisson
spherefun.poisson = staticmethod(_m_poisson.poisson)
from . import power as _m_power
spherefun.power = _m_power.power
from . import prod as _m_prod
spherefun.prod = _m_prod.prod
from . import projectOntoBMCI as _m_projectOntoBMCI
spherefun.projectOntoBMCI = _m_projectOntoBMCI.projectOntoBMCI
from . import qr as _m_qr
spherefun.qr = _m_qr.qr
from . import quad2d as _m_quad2d
spherefun.quad2d = _m_quad2d.quad2d
from . import rank as _m_rank
spherefun.rank = _m_rank.rank
from . import rdivide as _m_rdivide
spherefun.rdivide = _m_rdivide.rdivide
from . import real as _m_real
spherefun.real = _m_real.real
from . import restrict as _m_restrict
spherefun.restrict = _m_restrict.restrict
from . import roots as _m_roots
spherefun.roots = _m_roots.roots
from . import rotate as _m_rotate
spherefun.rotate = _m_rotate.rotate
from . import sample as _m_sample
spherefun.sample = _m_sample.sample
from . import sampleTest as _m_sampleTest
spherefun.sampleTest = _m_sampleTest.sampleTest
from . import simplify as _m_simplify
spherefun.simplify = _m_simplify.simplify
from . import sin as _m_sin
spherefun.sin = _m_sin.sin
from . import singleSignTest as _m_singleSignTest
spherefun.singleSignTest = _m_singleSignTest.singleSignTest
from . import sinh as _m_sinh
spherefun.sinh = _m_sinh.sinh
from . import size as _m_size
spherefun.size = _m_size.size
from . import sphf2cartf as _m_sphf2cartf
spherefun.sphf2cartf = staticmethod(_m_sphf2cartf.sphf2cartf)
from . import sphharm as _m_sphharm
spherefun.sphharm = staticmethod(_m_sphharm.sphharm)
from . import sqrt as _m_sqrt
spherefun.sqrt = _m_sqrt.sqrt
from . import squeeze as _m_squeeze
spherefun.squeeze = _m_squeeze.squeeze
from . import std as _m_std
spherefun.std = _m_std.std
from . import std2 as _m_std2
spherefun.std2 = _m_std2.std2
from . import subsref as _m_subsref
spherefun.subsref = _m_subsref.subsref
from . import sum as _m_sum
spherefun.sum = _m_sum.sum
from . import sum2 as _m_sum2
spherefun.sum2 = _m_sum2.sum2
from . import svd as _m_svd
spherefun.svd = _m_svd.svd
from . import tan as _m_tan
spherefun.tan = _m_tan.tan
from . import tand as _m_tand
spherefun.tand = _m_tand.tand
from . import tanh as _m_tanh
spherefun.tanh = _m_tanh.tanh
from . import times as _m_times
spherefun.times = _m_times.times
from . import trace as _m_trace
spherefun.trace = _m_trace.trace
from . import transpose as _m_transpose
spherefun.transpose = _m_transpose.transpose
from . import uminus as _m_uminus
spherefun.uminus = _m_uminus.uminus
from . import uplus as _m_uplus
spherefun.uplus = _m_uplus.uplus
from . import vals2coeffs as _m_vals2coeffs
spherefun.vals2coeffs = staticmethod(_m_vals2coeffs.vals2coeffs)
from . import vertcat as _m_vertcat
spherefun.vertcat = _m_vertcat.vertcat
from . import vscale as _m_vscale
spherefun.vscale = _m_vscale.vscale

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return spherefun.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return spherefun.plus(other, self)
spherefun.__add__ = _dunder_add
spherefun.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return spherefun.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return spherefun.minus(other, self)
spherefun.__sub__ = _dunder_sub
spherefun.__rsub__ = _dunder_rsub
spherefun.__neg__ = lambda self: spherefun.uminus(self)
spherefun.__pos__ = lambda self: spherefun.uplus(self)
def _dunder_mul(self: Any, other: Any) -> Any:
    if isinstance(other, spherefun):
        return spherefun.times(self, other)
    return spherefun.mtimes(self, other)
def _dunder_rmul(self: Any, other: Any) -> Any:
    return spherefun.mtimes(other, self)
spherefun.__mul__ = _dunder_mul
spherefun.__rmul__ = _dunder_rmul
spherefun.__matmul__ = lambda self, other: spherefun.mtimes(self, other)
def _dunder_truediv(self: Any, other: Any) -> Any:
    if isinstance(other, spherefun):
        return spherefun.rdivide(self, other)
    return spherefun.mrdivide(self, other)
def _dunder_rtruediv(self: Any, other: Any) -> Any:
    return spherefun.rdivide(other, self)
spherefun.__truediv__ = _dunder_truediv
spherefun.__rtruediv__ = _dunder_rtruediv
spherefun.__mldivide__ = lambda self, other: spherefun.mldivide(self, other)
spherefun.__pow__ = lambda self, other: spherefun.power(self, other)
spherefun.__rpow__ = lambda self, other: spherefun.power(other, self)
spherefun.__call__ = lambda self, *args: spherefun.feval(self, *args)
spherefun.__len__ = lambda self: int(ml.ml_scalar(spherefun.length(self)))
