"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/separableApprox.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class separableApprox(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.cols = ml.ml_empty()
        obj.rows = ml.ml_empty()
        obj.pivotValues = ml.ml_empty()
        obj.pivotLocations = ml.ml_empty()
        obj.domain = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1)

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return obj

# --- Bound standalone @ClassName/*.m methods ---
from . import abs as _m_abs
separableApprox.abs = _m_abs.abs
from . import biharm as _m_biharm
separableApprox.biharm = _m_biharm.biharm
from . import biharmonic as _m_biharmonic
separableApprox.biharmonic = _m_biharmonic.biharmonic
from . import cdr as _m_cdr
separableApprox.cdr = _m_cdr.cdr
from . import chebcoeffs2 as _m_chebcoeffs2
separableApprox.chebcoeffs2 = _m_chebcoeffs2.chebcoeffs2
from . import chol as _m_chol
separableApprox.chol = _m_chol.chol
from . import complex as _m_complex
separableApprox.complex = _m_complex.complex
from . import conj as _m_conj
separableApprox.conj = _m_conj.conj
from . import cos as _m_cos
separableApprox.cos = _m_cos.cos
from . import cosh as _m_cosh
separableApprox.cosh = _m_cosh.cosh
from . import ctranspose as _m_ctranspose
separableApprox.ctranspose = _m_ctranspose.ctranspose
from . import cumprod as _m_cumprod
separableApprox.cumprod = _m_cumprod.cumprod
from . import cumsum as _m_cumsum
separableApprox.cumsum = _m_cumsum.cumsum
from . import cumsum2 as _m_cumsum2
separableApprox.cumsum2 = _m_cumsum2.cumsum2
from . import dblquad as _m_dblquad
separableApprox.dblquad = _m_dblquad.dblquad
from . import diag as _m_diag
separableApprox.diag = _m_diag.diag
from . import diff as _m_diff
separableApprox.diff = _m_diff.diff
from . import domainCheck as _m_domainCheck
separableApprox.domainCheck = _m_domainCheck.domainCheck
from . import domainarea as _m_domainarea
separableApprox.domainarea = _m_domainarea.domainarea
from . import end as _m_end
separableApprox.end = _m_end.end
from . import exp as _m_exp
separableApprox.exp = _m_exp.exp
from . import feval as _m_feval
separableApprox.feval = _m_feval.feval
from . import fevalm as _m_fevalm
separableApprox.fevalm = _m_fevalm.fevalm
from . import flipdim as _m_flipdim
separableApprox.flipdim = _m_flipdim.flipdim
from . import fliplr as _m_fliplr
separableApprox.fliplr = _m_fliplr.fliplr
from . import flipud as _m_flipud
separableApprox.flipud = _m_flipud.flipud
from . import grad as _m_grad
separableApprox.grad = _m_grad.grad
from . import gradient as _m_gradient
separableApprox.gradient = _m_gradient.gradient
from . import horzcat as _m_horzcat
separableApprox.horzcat = _m_horzcat.horzcat
from . import imag as _m_imag
separableApprox.imag = _m_imag.imag
from . import integral as _m_integral
separableApprox.integral = _m_integral.integral
from . import integral2 as _m_integral2
separableApprox.integral2 = _m_integral2.integral2
from . import isempty as _m_isempty
separableApprox.isempty = _m_isempty.isempty
from . import isequal as _m_isequal
separableApprox.isequal = _m_isequal.isequal
from . import isreal as _m_isreal
separableApprox.isreal = _m_isreal.isreal
from . import iszero as _m_iszero
separableApprox.iszero = _m_iszero.iszero
from . import lap as _m_lap
separableApprox.lap = _m_lap.lap
from . import laplacian as _m_laplacian
separableApprox.laplacian = _m_laplacian.laplacian
from . import ldivide as _m_ldivide
separableApprox.ldivide = _m_ldivide.ldivide
from . import length as _m_length
separableApprox.length = _m_length.length
from . import log as _m_log
separableApprox.log = _m_log.log
from . import lu as _m_lu
separableApprox.lu = _m_lu.lu
from . import max as _m_max
separableApprox.max = _m_max.max
from . import max2 as _m_max2
separableApprox.max2 = _m_max2.max2
from . import mean as _m_mean
separableApprox.mean = _m_mean.mean
from . import mean2 as _m_mean2
separableApprox.mean2 = _m_mean2.mean2
from . import median as _m_median
separableApprox.median = _m_median.median
from . import min as _m_min
separableApprox.min = _m_min.min
from . import min2 as _m_min2
separableApprox.min2 = _m_min2.min2
from . import minandmax2 as _m_minandmax2
separableApprox.minandmax2 = _m_minandmax2.minandmax2
from . import minandmax2est as _m_minandmax2est
separableApprox.minandmax2est = _m_minandmax2est.minandmax2est
from . import minus as _m_minus
separableApprox.minus = _m_minus.minus
from . import mldivide as _m_mldivide
separableApprox.mldivide = _m_mldivide.mldivide
from . import mrdivide as _m_mrdivide
separableApprox.mrdivide = _m_mrdivide.mrdivide
from . import mtimes as _m_mtimes
separableApprox.mtimes = _m_mtimes.mtimes
from . import norm as _m_norm
separableApprox.norm = _m_norm.norm
from . import normalizePivots as _m_normalizePivots
separableApprox.normalizePivots = _m_normalizePivots.normalizePivots
from . import normalizeRowsAndCols as _m_normalizeRowsAndCols
separableApprox.normalizeRowsAndCols = _m_normalizeRowsAndCols.normalizeRowsAndCols
from . import pivotplot as _m_pivotplot
separableApprox.pivotplot = _m_pivotplot.pivotplot
from . import pivots as _m_pivots
separableApprox.pivots = _m_pivots.pivots
from . import plus as _m_plus
separableApprox.plus = _m_plus.plus
from . import power as _m_power
separableApprox.power = _m_power.power
from . import prod as _m_prod
separableApprox.prod = _m_prod.prod
from . import qr as _m_qr
separableApprox.qr = _m_qr.qr
from . import quad2d as _m_quad2d
separableApprox.quad2d = _m_quad2d.quad2d
from . import rank as _m_rank
separableApprox.rank = _m_rank.rank
from . import rdivide as _m_rdivide
separableApprox.rdivide = _m_rdivide.rdivide
from . import real as _m_real
separableApprox.real = _m_real.real
from . import restrict as _m_restrict
separableApprox.restrict = _m_restrict.restrict
from . import roots as _m_roots
separableApprox.roots = _m_roots.roots
from . import sampleTest as _m_sampleTest
separableApprox.sampleTest = _m_sampleTest.sampleTest
from . import simplify as _m_simplify
separableApprox.simplify = _m_simplify.simplify
from . import sin as _m_sin
separableApprox.sin = _m_sin.sin
from . import singleSignTest as _m_singleSignTest
separableApprox.singleSignTest = _m_singleSignTest.singleSignTest
from . import sinh as _m_sinh
separableApprox.sinh = _m_sinh.sinh
from . import size as _m_size
separableApprox.size = _m_size.size
from . import sqrt as _m_sqrt
separableApprox.sqrt = _m_sqrt.sqrt
from . import squeeze as _m_squeeze
separableApprox.squeeze = _m_squeeze.squeeze
from . import std as _m_std
separableApprox.std = _m_std.std
from . import std2 as _m_std2
separableApprox.std2 = _m_std2.std2
from . import subsref as _m_subsref
separableApprox.subsref = _m_subsref.subsref
from . import sum as _m_sum
separableApprox.sum = _m_sum.sum
from . import sum2 as _m_sum2
separableApprox.sum2 = _m_sum2.sum2
from . import svd as _m_svd
separableApprox.svd = _m_svd.svd
from . import tan as _m_tan
separableApprox.tan = _m_tan.tan
from . import tand as _m_tand
separableApprox.tand = _m_tand.tand
from . import tanh as _m_tanh
separableApprox.tanh = _m_tanh.tanh
from . import times as _m_times
separableApprox.times = _m_times.times
from . import trace as _m_trace
separableApprox.trace = _m_trace.trace
from . import transpose as _m_transpose
separableApprox.transpose = _m_transpose.transpose
from . import uminus as _m_uminus
separableApprox.uminus = _m_uminus.uminus
from . import uplus as _m_uplus
separableApprox.uplus = _m_uplus.uplus
from . import vertcat as _m_vertcat
separableApprox.vertcat = _m_vertcat.vertcat
from . import vscale as _m_vscale
separableApprox.vscale = _m_vscale.vscale

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return separableApprox.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return separableApprox.plus(other, self)
separableApprox.__add__ = _dunder_add
separableApprox.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return separableApprox.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return separableApprox.minus(other, self)
separableApprox.__sub__ = _dunder_sub
separableApprox.__rsub__ = _dunder_rsub
separableApprox.__neg__ = lambda self: separableApprox.uminus(self)
separableApprox.__pos__ = lambda self: separableApprox.uplus(self)
def _dunder_mul(self: Any, other: Any) -> Any:
    if isinstance(other, separableApprox):
        return separableApprox.times(self, other)
    return separableApprox.mtimes(self, other)
def _dunder_rmul(self: Any, other: Any) -> Any:
    return separableApprox.mtimes(other, self)
separableApprox.__mul__ = _dunder_mul
separableApprox.__rmul__ = _dunder_rmul
separableApprox.__matmul__ = lambda self, other: separableApprox.mtimes(self, other)
def _dunder_truediv(self: Any, other: Any) -> Any:
    if isinstance(other, separableApprox):
        return separableApprox.rdivide(self, other)
    return separableApprox.mrdivide(self, other)
def _dunder_rtruediv(self: Any, other: Any) -> Any:
    return separableApprox.rdivide(other, self)
separableApprox.__truediv__ = _dunder_truediv
separableApprox.__rtruediv__ = _dunder_rtruediv
separableApprox.__mldivide__ = lambda self, other: separableApprox.mldivide(self, other)
separableApprox.__pow__ = lambda self, other: separableApprox.power(self, other)
separableApprox.__rpow__ = lambda self, other: separableApprox.power(other, self)
separableApprox.__call__ = lambda self, *args: separableApprox.feval(self, *args)
separableApprox.__len__ = lambda self: int(ml.ml_scalar(separableApprox.length(self)))
