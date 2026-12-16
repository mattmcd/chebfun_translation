"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/chebtech.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated.smoothfun._class import smoothfun as smoothfun

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class chebtech(smoothfun):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.coeffs = ml.ml_empty()
        obj.ishappy = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return obj

# --- Bound standalone @ClassName/*.m methods ---
from . import abs as _m_abs
chebtech.abs = _m_abs.abs
from . import and_ as _m_and_
chebtech.and_ = _m_and_.and_
from . import any as _m_any
chebtech.any = _m_any.any
from . import assignColumns as _m_assignColumns
chebtech.assignColumns = _m_assignColumns.assignColumns
from . import cancelExponents as _m_cancelExponents
chebtech.cancelExponents = _m_cancelExponents.cancelExponents
from . import cell2mat as _m_cell2mat
chebtech.cell2mat = _m_cell2mat.cell2mat
from . import chebTcoeffs2chebUcoeffs as _m_chebTcoeffs2chebUcoeffs
chebtech.chebTcoeffs2chebUcoeffs = staticmethod(_m_chebTcoeffs2chebUcoeffs.chebTcoeffs2chebUcoeffs)
from . import chebcoeffs as _m_chebcoeffs
chebtech.chebcoeffs = _m_chebcoeffs.chebcoeffs
from . import classicCheck as _m_classicCheck
chebtech.classicCheck = _m_classicCheck.classicCheck
from . import clenshaw as _m_clenshaw
chebtech.clenshaw = staticmethod(_m_clenshaw.clenshaw)
from . import compose as _m_compose
chebtech.compose = _m_compose.compose
from . import conj as _m_conj
chebtech.conj = _m_conj.conj
from . import constructorTurbo as _m_constructorTurbo
chebtech.constructorTurbo = _m_constructorTurbo.constructorTurbo
from . import ctranspose as _m_ctranspose
chebtech.ctranspose = _m_ctranspose.ctranspose
from . import cumsum as _m_cumsum
chebtech.cumsum = _m_cumsum.cumsum
from . import diff as _m_diff
chebtech.diff = _m_diff.diff
from . import dispData as _m_dispData
chebtech.dispData = _m_dispData.dispData
from . import extractBoundaryRoots as _m_extractBoundaryRoots
chebtech.extractBoundaryRoots = _m_extractBoundaryRoots.extractBoundaryRoots
from . import extractColumns as _m_extractColumns
chebtech.extractColumns = _m_extractColumns.extractColumns
from . import extrapolate as _m_extrapolate
chebtech.extrapolate = _m_extrapolate.extrapolate
from . import feval as _m_feval
chebtech.feval = _m_feval.feval
from . import fix as _m_fix
chebtech.fix = _m_fix.fix
from . import fliplr as _m_fliplr
chebtech.fliplr = _m_fliplr.fliplr
from . import flipud as _m_flipud
chebtech.flipud = _m_flipud.flipud
from . import floor as _m_floor
chebtech.floor = _m_floor.floor
from . import fracInt as _m_fracInt
chebtech.fracInt = _m_fracInt.fracInt
from . import getvscl as _m_getvscl
chebtech.getvscl = _m_getvscl.getvscl
from . import happinessCheck as _m_happinessCheck
chebtech.happinessCheck = _m_happinessCheck.happinessCheck
from . import horzcat as _m_horzcat
chebtech.horzcat = _m_horzcat.horzcat
from . import imag as _m_imag
chebtech.imag = _m_imag.imag
from . import innerProduct as _m_innerProduct
chebtech.innerProduct = _m_innerProduct.innerProduct
from . import isdecay as _m_isdecay
chebtech.isdecay = _m_isdecay.isdecay
from . import isempty as _m_isempty
chebtech.isempty = _m_isempty.isempty
from . import isequal as _m_isequal
chebtech.isequal = _m_isequal.isequal
from . import isfinite as _m_isfinite
chebtech.isfinite = _m_isfinite.isfinite
from . import isinf as _m_isinf
chebtech.isinf = _m_isinf.isinf
from . import isnan as _m_isnan
chebtech.isnan = _m_isnan.isnan
from . import isreal as _m_isreal
chebtech.isreal = _m_isreal.isreal
from . import iszero as _m_iszero
chebtech.iszero = _m_iszero.iszero
from . import jaccoeffs as _m_jaccoeffs
chebtech.jaccoeffs = _m_jaccoeffs.jaccoeffs
from . import ldivide as _m_ldivide
chebtech.ldivide = _m_ldivide.ldivide
from . import legcoeffs as _m_legcoeffs
chebtech.legcoeffs = _m_legcoeffs.legcoeffs
from . import length as _m_length
chebtech.length = _m_length.length
from . import linopV4Check as _m_linopV4Check
chebtech.linopV4Check = _m_linopV4Check.linopV4Check
from . import logical as _m_logical
chebtech.logical = _m_logical.logical
from . import looseCheck as _m_looseCheck
chebtech.looseCheck = _m_looseCheck.looseCheck
from . import lval as _m_lval
chebtech.lval = _m_lval.lval
from . import mat2cell as _m_mat2cell
chebtech.mat2cell = _m_mat2cell.mat2cell
from . import max as _m_max
chebtech.max = _m_max.max
from . import min as _m_min
chebtech.min = _m_min.min
from . import minandmax as _m_minandmax
chebtech.minandmax = _m_minandmax.minandmax
from . import minus as _m_minus
chebtech.minus = _m_minus.minus
from . import mldivide as _m_mldivide
chebtech.mldivide = _m_mldivide.mldivide
from . import mrdivide as _m_mrdivide
chebtech.mrdivide = _m_mrdivide.mrdivide
from . import mtimes as _m_mtimes
chebtech.mtimes = _m_mtimes.mtimes
from . import normest as _m_normest
chebtech.normest = _m_normest.normest
from . import not_ as _m_not_
chebtech.not_ = _m_not_.not_
from . import or_ as _m_or_
chebtech.or_ = _m_or_.or_
from . import parseDataInputs as _m_parseDataInputs
chebtech.parseDataInputs = staticmethod(_m_parseDataInputs.parseDataInputs)
from . import plateauCheck as _m_plateauCheck
chebtech.plateauCheck = _m_plateauCheck.plateauCheck
from . import plus as _m_plus
chebtech.plus = _m_plus.plus
from . import points as _m_points
chebtech.points = _m_points.points
from . import poly as _m_poly
chebtech.poly = _m_poly.poly
from . import polyfit as _m_polyfit
chebtech.polyfit = _m_polyfit.polyfit
from . import populate as _m_populate
chebtech.populate = _m_populate.populate
from . import power as _m_power
chebtech.power = _m_power.power
from . import prolong as _m_prolong
chebtech.prolong = _m_prolong.prolong
from . import qr as _m_qr
chebtech.qr = _m_qr.qr
from . import rdivide as _m_rdivide
chebtech.rdivide = _m_rdivide.rdivide
from . import real as _m_real
chebtech.real = _m_real.real
from . import restrict as _m_restrict
chebtech.restrict = _m_restrict.restrict
from . import roots as _m_roots
chebtech.roots = _m_roots.roots
from . import round as _m_round
chebtech.round = _m_round.round
from . import rval as _m_rval
chebtech.rval = _m_rval.rval
from . import sample as _m_sample
chebtech.sample = _m_sample.sample
from . import sampleTest as _m_sampleTest
chebtech.sampleTest = _m_sampleTest.sampleTest
from . import sign as _m_sign
chebtech.sign = _m_sign.sign
from . import simplify as _m_simplify
chebtech.simplify = _m_simplify.simplify
from . import size as _m_size
chebtech.size = _m_size.size
from . import standardCheck as _m_standardCheck
chebtech.standardCheck = _m_standardCheck.standardCheck
from . import strictCheck as _m_strictCheck
chebtech.strictCheck = _m_strictCheck.strictCheck
from . import sum as _m_sum
chebtech.sum = _m_sum.sum
from . import techPref as _m_techPref
chebtech.techPref = staticmethod(_m_techPref.techPref)
from . import times as _m_times
chebtech.times = _m_times.times
from . import transpose as _m_transpose
chebtech.transpose = _m_transpose.transpose
from . import trigcoeffs as _m_trigcoeffs
chebtech.trigcoeffs = _m_trigcoeffs.trigcoeffs
from . import uminus as _m_uminus
chebtech.uminus = _m_uminus.uminus
from . import uplus as _m_uplus
chebtech.uplus = _m_uplus.uplus
from . import vscale as _m_vscale
chebtech.vscale = _m_vscale.vscale

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return chebtech.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return chebtech.plus(other, self)
chebtech.__add__ = _dunder_add
chebtech.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return chebtech.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return chebtech.minus(other, self)
chebtech.__sub__ = _dunder_sub
chebtech.__rsub__ = _dunder_rsub
chebtech.__neg__ = lambda self: chebtech.uminus(self)
chebtech.__pos__ = lambda self: chebtech.uplus(self)
def _dunder_mul(self: Any, other: Any) -> Any:
    if isinstance(other, chebtech):
        return chebtech.times(self, other)
    return chebtech.mtimes(self, other)
def _dunder_rmul(self: Any, other: Any) -> Any:
    return chebtech.mtimes(other, self)
chebtech.__mul__ = _dunder_mul
chebtech.__rmul__ = _dunder_rmul
chebtech.__matmul__ = lambda self, other: chebtech.mtimes(self, other)
def _dunder_truediv(self: Any, other: Any) -> Any:
    if isinstance(other, chebtech):
        return chebtech.rdivide(self, other)
    return chebtech.mrdivide(self, other)
def _dunder_rtruediv(self: Any, other: Any) -> Any:
    return chebtech.rdivide(other, self)
chebtech.__truediv__ = _dunder_truediv
chebtech.__rtruediv__ = _dunder_rtruediv
chebtech.__mldivide__ = lambda self, other: chebtech.mldivide(self, other)
chebtech.__pow__ = lambda self, other: chebtech.power(self, other)
chebtech.__rpow__ = lambda self, other: chebtech.power(other, self)
chebtech.__call__ = lambda self, *args: chebtech.feval(self, *args)
chebtech.__len__ = lambda self: int(ml.ml_scalar(chebtech.length(self)))
