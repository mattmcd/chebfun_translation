"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/trigtech.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated.smoothfun._class import smoothfun as smoothfun
from chebfun_target.translated._lazy import LazySymbol
trigcolloc = LazySymbol('chebfun_target.translated.trigcolloc._class', 'trigcolloc')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class trigtech(smoothfun):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.values = ml.ml_empty()
        obj.coeffs = ml.ml_empty()
        obj.ishappy = ml.ml_empty()
        obj.isReal = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'trigtech'):
            return getattr(_arg0_cls, 'trigtech')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(obj: Any, op: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (op, data, pref) if _a is not _UNSET])
        vals = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 0)) or ml.ml_bool(ml.isempty(op)))):
            return obj
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(data)))):
            data = ml.struct()
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(pref)))):
            pref = trigtech.techPref()
        else:
            pref = trigtech.techPref(pref)
        data = trigtech.parseDataInputs(data, pref)
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not((ml.ml_bool(ml.isnumeric(op)) or ml.ml_bool(ml.iscell(op))))) and ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(pref, 'fixedLength')))))) and ml.ml_bool(ml.ml_not(ml.isnan(ml.ml_getfield(pref, 'fixedLength')))))):
            vals = ml.feval(op, ml.ml_vertcat(trigtech.trigpts(ml.ml_getfield(pref, 'fixedLength')), 1))
            vals = ml.ml_set_cow(vals, ml.ml_mtimes(0.5, ml.ml_add(ml.ml_get(vals, 1, ml.ML_COLON), ml.ml_get(vals, ml.ml_end(vals, 0, 2), ml.ML_COLON))), 1, ml.ML_COLON)
            vals = ml.ml_get(vals, ml.ml_colon(1, ml.ml_sub(ml.ml_end(vals, 0, 2), 1)), ml.ML_COLON)
            op = vals
        obj = ml.ml_dispatch('populate', obj, op, data, pref)
        if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(op)) or ml.ml_bool(ml.iscell(op)))) and ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(pref, 'fixedLength')))))) and ml.ml_bool(ml.ml_not(ml.isnan(ml.ml_getfield(pref, 'fixedLength')))))):
            obj = ml.ml_dispatch('prolong', obj, ml.ml_getfield(pref, 'fixedLength'))
        return obj

    def isPeriodicTech(f: Any) -> Any:
        out = ml.ml_empty()
        out = 1
        return out

    @staticmethod
    def returnValsDisc() -> Any:
        disc = ml.ml_empty()
        disc = trigcolloc
        return disc

# --- Bound standalone @ClassName/*.m methods ---
from . import abs as _m_abs
trigtech.abs = _m_abs.abs
from . import alias as _m_alias
trigtech.alias = staticmethod(_m_alias.alias)
from . import and_ as _m_and_
trigtech.and_ = _m_and_.and_
from . import any as _m_any
trigtech.any = _m_any.any
from . import assignColumns as _m_assignColumns
trigtech.assignColumns = _m_assignColumns.assignColumns
from . import cell2mat as _m_cell2mat
trigtech.cell2mat = _m_cell2mat.cell2mat
from . import chebcoeffs as _m_chebcoeffs
trigtech.chebcoeffs = _m_chebcoeffs.chebcoeffs
from . import circconv as _m_circconv
trigtech.circconv = _m_circconv.circconv
from . import circshift as _m_circshift
trigtech.circshift = _m_circshift.circshift
from . import classicCheck as _m_classicCheck
trigtech.classicCheck = _m_classicCheck.classicCheck
from . import coeffs2vals as _m_coeffs2vals
trigtech.coeffs2vals = staticmethod(_m_coeffs2vals.coeffs2vals)
from . import compose as _m_compose
trigtech.compose = _m_compose.compose
from . import conj as _m_conj
trigtech.conj = _m_conj.conj
from . import conv as _m_conv
trigtech.conv = _m_conv.conv
from . import ctranspose as _m_ctranspose
trigtech.ctranspose = _m_ctranspose.ctranspose
from . import cumsum as _m_cumsum
trigtech.cumsum = _m_cumsum.cumsum
from . import diff as _m_diff
trigtech.diff = _m_diff.diff
from . import diffmat as _m_diffmat
trigtech.diffmat = staticmethod(_m_diffmat.diffmat)
from . import dispData as _m_dispData
trigtech.dispData = _m_dispData.dispData
from . import domainCheck as _m_domainCheck
trigtech.domainCheck = _m_domainCheck.domainCheck
from . import extractColumns as _m_extractColumns
trigtech.extractColumns = _m_extractColumns.extractColumns
from . import feval as _m_feval
trigtech.feval = _m_feval.feval
from . import fliplr as _m_fliplr
trigtech.fliplr = _m_fliplr.fliplr
from . import flipud as _m_flipud
trigtech.flipud = _m_flipud.flipud
from . import fracInt as _m_fracInt
trigtech.fracInt = _m_fracInt.fracInt
from . import get as _m_get
trigtech.get = _m_get.get
from . import happinessCheck as _m_happinessCheck
trigtech.happinessCheck = _m_happinessCheck.happinessCheck
from . import horner as _m_horner
trigtech.horner = staticmethod(_m_horner.horner)
from . import horzcat as _m_horzcat
trigtech.horzcat = _m_horzcat.horzcat
from . import imag as _m_imag
trigtech.imag = _m_imag.imag
from . import innerProduct as _m_innerProduct
trigtech.innerProduct = _m_innerProduct.innerProduct
from . import isempty as _m_isempty
trigtech.isempty = _m_isempty.isempty
from . import isequal as _m_isequal
trigtech.isequal = _m_isequal.isequal
from . import isfinite as _m_isfinite
trigtech.isfinite = _m_isfinite.isfinite
from . import isinf as _m_isinf
trigtech.isinf = _m_isinf.isinf
from . import isnan as _m_isnan
trigtech.isnan = _m_isnan.isnan
from . import isreal as _m_isreal
trigtech.isreal = _m_isreal.isreal
from . import iszero as _m_iszero
trigtech.iszero = _m_iszero.iszero
from . import jaccoeffs as _m_jaccoeffs
trigtech.jaccoeffs = _m_jaccoeffs.jaccoeffs
from . import ldivide as _m_ldivide
trigtech.ldivide = _m_ldivide.ldivide
from . import legcoeffs as _m_legcoeffs
trigtech.legcoeffs = _m_legcoeffs.legcoeffs
from . import length as _m_length
trigtech.length = _m_length.length
from . import make as _m_make
trigtech.make = staticmethod(_m_make.make)
from . import mat2cell as _m_mat2cell
trigtech.mat2cell = _m_mat2cell.mat2cell
from . import max as _m_max
trigtech.max = _m_max.max
from . import min as _m_min
trigtech.min = _m_min.min
from . import minandmax as _m_minandmax
trigtech.minandmax = _m_minandmax.minandmax
from . import minus as _m_minus
trigtech.minus = _m_minus.minus
from . import mldivide as _m_mldivide
trigtech.mldivide = _m_mldivide.mldivide
from . import mrdivide as _m_mrdivide
trigtech.mrdivide = _m_mrdivide.mrdivide
from . import mtimes as _m_mtimes
trigtech.mtimes = _m_mtimes.mtimes
from . import normest as _m_normest
trigtech.normest = _m_normest.normest
from . import or_ as _m_or_
trigtech.or_ = _m_or_.or_
from . import parseDataInputs as _m_parseDataInputs
trigtech.parseDataInputs = staticmethod(_m_parseDataInputs.parseDataInputs)
from . import plateauCheck as _m_plateauCheck
trigtech.plateauCheck = _m_plateauCheck.plateauCheck
from . import plus as _m_plus
trigtech.plus = _m_plus.plus
from . import points as _m_points
trigtech.points = _m_points.points
from . import poly as _m_poly
trigtech.poly = _m_poly.poly
from . import populate as _m_populate
trigtech.populate = _m_populate.populate
from . import power as _m_power
trigtech.power = _m_power.power
from . import prolong as _m_prolong
trigtech.prolong = _m_prolong.prolong
from . import qr as _m_qr
trigtech.qr = _m_qr.qr
from . import quadwts as _m_quadwts
trigtech.quadwts = staticmethod(_m_quadwts.quadwts)
from . import rdivide as _m_rdivide
trigtech.rdivide = _m_rdivide.rdivide
from . import real as _m_real
trigtech.real = _m_real.real
from . import refine as _m_refine
trigtech.refine = staticmethod(_m_refine.refine)
from . import restrict as _m_restrict
trigtech.restrict = _m_restrict.restrict
from . import roots as _m_roots
trigtech.roots = _m_roots.roots
from . import sample as _m_sample
trigtech.sample = _m_sample.sample
from . import sampleTest as _m_sampleTest
trigtech.sampleTest = _m_sampleTest.sampleTest
from . import sign as _m_sign
trigtech.sign = _m_sign.sign
from . import simplify as _m_simplify
trigtech.simplify = _m_simplify.simplify
from . import size as _m_size
trigtech.size = _m_size.size
from . import standardCheck as _m_standardCheck
trigtech.standardCheck = _m_standardCheck.standardCheck
from . import sum as _m_sum
trigtech.sum = _m_sum.sum
from . import techPref as _m_techPref
trigtech.techPref = staticmethod(_m_techPref.techPref)
from . import tensorGrid as _m_tensorGrid
trigtech.tensorGrid = staticmethod(_m_tensorGrid.tensorGrid)
from . import times as _m_times
trigtech.times = _m_times.times
from . import transpose as _m_transpose
trigtech.transpose = _m_transpose.transpose
from . import trigcoeffs as _m_trigcoeffs
trigtech.trigcoeffs = _m_trigcoeffs.trigcoeffs
from . import trigpts as _m_trigpts
trigtech.trigpts = staticmethod(_m_trigpts.trigpts)
from . import truncCoeffs as _m_truncCoeffs
trigtech.truncCoeffs = _m_truncCoeffs.truncCoeffs
from . import uminus as _m_uminus
trigtech.uminus = _m_uminus.uminus
from . import uplus as _m_uplus
trigtech.uplus = _m_uplus.uplus
from . import vals2coeffs as _m_vals2coeffs
trigtech.vals2coeffs = staticmethod(_m_vals2coeffs.vals2coeffs)
from . import vscale as _m_vscale
trigtech.vscale = _m_vscale.vscale

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return trigtech.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return trigtech.plus(other, self)
trigtech.__add__ = _dunder_add
trigtech.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return trigtech.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return trigtech.minus(other, self)
trigtech.__sub__ = _dunder_sub
trigtech.__rsub__ = _dunder_rsub
trigtech.__neg__ = lambda self: trigtech.uminus(self)
trigtech.__pos__ = lambda self: trigtech.uplus(self)
def _dunder_mul(self: Any, other: Any) -> Any:
    if isinstance(other, trigtech):
        return trigtech.times(self, other)
    return trigtech.mtimes(self, other)
def _dunder_rmul(self: Any, other: Any) -> Any:
    return trigtech.mtimes(other, self)
trigtech.__mul__ = _dunder_mul
trigtech.__rmul__ = _dunder_rmul
trigtech.__matmul__ = lambda self, other: trigtech.mtimes(self, other)
def _dunder_truediv(self: Any, other: Any) -> Any:
    if isinstance(other, trigtech):
        return trigtech.rdivide(self, other)
    return trigtech.mrdivide(self, other)
def _dunder_rtruediv(self: Any, other: Any) -> Any:
    return trigtech.rdivide(other, self)
trigtech.__truediv__ = _dunder_truediv
trigtech.__rtruediv__ = _dunder_rtruediv
trigtech.__mldivide__ = lambda self, other: trigtech.mldivide(self, other)
trigtech.__pow__ = lambda self, other: trigtech.power(self, other)
trigtech.__rpow__ = lambda self, other: trigtech.power(other, self)
trigtech.__call__ = lambda self, *args: trigtech.feval(self, *args)
trigtech.__len__ = lambda self: int(ml.ml_scalar(trigtech.length(self)))
