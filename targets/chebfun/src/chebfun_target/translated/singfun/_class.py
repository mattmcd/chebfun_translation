"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/singfun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated.onefun._class import onefun as onefun
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class singfun(onefun):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.smoothPart = ml.ml_empty()
        obj.exponents = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'singfun'):
            return getattr(_arg0_cls, 'singfun')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(obj: Any, op: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (op, data, pref) if _a is not _UNSET])
        if ml.ml_bool(ml.ml_lt(_nargin, 1)):
            obj = ml.ml_setfield(obj, 'smoothPart', ml.ml_empty())
            obj = ml.ml_setfield(obj, 'exponents', ml.ml_empty())
            return obj
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(data)))):
            data = ml.struct()
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(pref)))):
            pref = chebfunpref()
        else:
            pref = chebfunpref(pref)
        data = parseDataInputs(data, pref)
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            if ml.ml_bool(ml.isa(op, 'singfun')):
                obj = op
                return obj
            elif ml.ml_bool(ml.isa(op, 'smoothfun')):
                obj = ml.ml_setfield(obj, 'smoothPart', op)
                obj = ml.ml_setfield(obj, 'exponents', ml.ml_horzcat(0, 0))
                return obj
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(data, 'exponents')))):
            if ml.ml_bool((ml.ml_bool(ml.any(ml.ml_ne(ml.size(ml.ml_getfield(data, 'exponents')), ml.ml_horzcat(1, 2)))) or ml.ml_bool(ml.ml_not(ml.isa(ml.ml_getfield(data, 'exponents'), 'double'))))):
                ml.error('CHEBFUN:SINGFUN:singfun:badExponents', 'Exponents must be a 1x2 vector of doubles.')
            maskNaN = ml.isnan(ml.ml_getfield(data, 'exponents'))
            if ml.ml_bool(ml.any(maskNaN)):
                tmpExps = singfun.findSingExponents(op, ml.ml_getfield(data, 'singType'))
                _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(data, 'exponents'), ml.ml_get(tmpExps, maskNaN), maskNaN)
                data = ml.ml_setfield(data, 'exponents', _nested_tmp)
            obj = ml.ml_setfield(obj, 'exponents', ml.ml_getfield(data, 'exponents'))
        else:
            obj = ml.ml_setfield(obj, 'exponents', singfun.findSingExponents(op, ml.ml_getfield(data, 'singType')))
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isnumeric(op))) and ml.ml_bool(ml.ml_not(ml.isa(op, 'function_handle'))))) and ml.ml_bool(ml.ml_not(ml.isa(op, 'smoothfun'))))):
            ml.error('CHEBFUN:SINGFUN:singfun:badOp', ml.ml_horzcat('First argument must be a function handle or a ', 'SMOOTHFUN, not a %s.'), ml.class_(op))
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(op)) and ml.ml_bool(ml.ml_gt(ml.size(op, 2), 1)))) or ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isnumeric(op))) and ml.ml_bool(ml.ml_gt(ml.size(ml.feval(op, 0), 2), 1)))))):
            ml.error('CHEBFUN:SINGFUN:singfun:arrayValued', 'SINGFUN does not support array-valued construction.')
        if ml.ml_bool(ml.any(ml.ml_lt(ml.ml_getfield(obj, 'exponents'), 0))):
            _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'techPrefs'), 'extrapolate', ml.true)
            pref = ml.ml_setfield(pref, 'techPrefs', _nested_tmp)
        if ml.ml_bool(ml.isa(op, 'smoothfun')):
            obj = ml.ml_setfield(obj, 'smoothPart', op)
        elif ml.ml_bool(ml.isnumeric(op)):
            obj = ml.ml_setfield(obj, 'smoothPart', singfun.constructSmoothPart(op, data, pref))
        else:
            if ml.ml_bool(ml.any(ml.ml_getfield(obj, 'exponents'))):
                pref = ml.ml_setfield(pref, 'chebfuneps', ml.max(ml.ml_getfield(pref, 'chebfuneps'), 1e-14))
            smoothOp = singOp2SmoothOp(op, ml.ml_getfield(obj, 'exponents'))
            obj = ml.ml_setfield(obj, 'smoothPart', singfun.constructSmoothPart(smoothOp, data, pref))
        return obj

    def isPeriodicTech(f: Any) -> Any:
        out = ml.ml_empty()
        out = ml.ml_dispatch('isPeriodicTech', ml.ml_getfield(f, 'smoothPart'))
        return out


def singOp2SmoothOp(op: Any = _UNSET, exponents: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.all(exponents)):
        op = (lambda exponents=exponents, op=op: (lambda x: ml.ml_rdivide(ml.ml_get(op, x), ml.ml_times(ml.ml_power(ml.ml_add(1, x), ml.ml_get(exponents, 1)), ml.ml_power(ml.ml_sub(1, x), ml.ml_get(exponents, 2))))))()
    elif ml.ml_bool(ml.ml_get(exponents, 1)):
        op = (lambda exponents=exponents, op=op: (lambda x: ml.ml_rdivide(ml.ml_get(op, x), ml.ml_power(ml.ml_add(1, x), ml.ml_get(exponents, 1)))))()
    elif ml.ml_bool(ml.ml_get(exponents, 2)):
        op = (lambda exponents=exponents, op=op: (lambda x: ml.ml_rdivide(ml.ml_get(op, x), ml.ml_power(ml.ml_sub(1, x), ml.ml_get(exponents, 2)))))()
    return op

def parseDataInputs(data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    if data is not _UNSET:
        data = ml.ml_copy(data)
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isfield(data, 'exponents'))) or ml.ml_bool(ml.isempty(ml.ml_getfield(data, 'exponents'))))):
        data = ml.ml_setfield(data, 'exponents', ml.ml_empty())
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isfield(data, 'singType'))) or ml.ml_bool(ml.isempty(ml.ml_getfield(data, 'singType'))))):
        defaultSingType = ml.ml_getfield(ml.ml_getfield(pref, 'blowupPrefs'), 'defaultSingType')
        data = ml.ml_setfield(data, 'singType', ml.ml_cell((defaultSingType, defaultSingType)))
    return data

# --- Bound standalone @ClassName/*.m methods ---
from . import abs as _m_abs
singfun.abs = _m_abs.abs
from . import and_ as _m_and_
singfun.and_ = _m_and_.and_
from . import any as _m_any
singfun.any = _m_any.any
from . import cancelExponents as _m_cancelExponents
singfun.cancelExponents = _m_cancelExponents.cancelExponents
from . import cell2mat as _m_cell2mat
singfun.cell2mat = _m_cell2mat.cell2mat
from . import chebcoeffs as _m_chebcoeffs
singfun.chebcoeffs = _m_chebcoeffs.chebcoeffs
from . import compose as _m_compose
singfun.compose = _m_compose.compose
from . import conj as _m_conj
singfun.conj = _m_conj.conj
from . import constructSmoothPart as _m_constructSmoothPart
singfun.constructSmoothPart = staticmethod(_m_constructSmoothPart.constructSmoothPart)
from . import ctranspose as _m_ctranspose
singfun.ctranspose = _m_ctranspose.ctranspose
from . import cumsum as _m_cumsum
singfun.cumsum = _m_cumsum.cumsum
from . import diff as _m_diff
singfun.diff = _m_diff.diff
from . import dispData as _m_dispData
singfun.dispData = _m_dispData.dispData
from . import extractBoundaryRoots as _m_extractBoundaryRoots
singfun.extractBoundaryRoots = _m_extractBoundaryRoots.extractBoundaryRoots
from . import extractColumns as _m_extractColumns
singfun.extractColumns = _m_extractColumns.extractColumns
from . import feval as _m_feval
singfun.feval = _m_feval.feval
from . import findPoleOrder as _m_findPoleOrder
singfun.findPoleOrder = staticmethod(_m_findPoleOrder.findPoleOrder)
from . import findSingExponents as _m_findSingExponents
singfun.findSingExponents = staticmethod(_m_findSingExponents.findSingExponents)
from . import findSingOrder as _m_findSingOrder
singfun.findSingOrder = staticmethod(_m_findSingOrder.findSingOrder)
from . import fix as _m_fix
singfun.fix = _m_fix.fix
from . import fliplr as _m_fliplr
singfun.fliplr = _m_fliplr.fliplr
from . import flipud as _m_flipud
singfun.flipud = _m_flipud.flipud
from . import floor as _m_floor
singfun.floor = _m_floor.floor
from . import fracInt as _m_fracInt
singfun.fracInt = _m_fracInt.fracInt
from . import get as _m_get
singfun.get = _m_get.get
from . import imag as _m_imag
singfun.imag = _m_imag.imag
from . import innerProduct as _m_innerProduct
singfun.innerProduct = _m_innerProduct.innerProduct
from . import isdecay as _m_isdecay
singfun.isdecay = _m_isdecay.isdecay
from . import isempty as _m_isempty
singfun.isempty = _m_isempty.isempty
from . import isequal as _m_isequal
singfun.isequal = _m_isequal.isequal
from . import isfinite as _m_isfinite
singfun.isfinite = _m_isfinite.isfinite
from . import isinf as _m_isinf
singfun.isinf = _m_isinf.isinf
from . import isnan as _m_isnan
singfun.isnan = _m_isnan.isnan
from . import isreal as _m_isreal
singfun.isreal = _m_isreal.isreal
from . import issmooth as _m_issmooth
singfun.issmooth = _m_issmooth.issmooth
from . import iszero as _m_iszero
singfun.iszero = _m_iszero.iszero
from . import jaccoeffs as _m_jaccoeffs
singfun.jaccoeffs = _m_jaccoeffs.jaccoeffs
from . import ldivide as _m_ldivide
singfun.ldivide = _m_ldivide.ldivide
from . import legcoeffs as _m_legcoeffs
singfun.legcoeffs = _m_legcoeffs.legcoeffs
from . import length as _m_length
singfun.length = _m_length.length
from . import logical as _m_logical
singfun.logical = _m_logical.logical
from . import make as _m_make
singfun.make = staticmethod(_m_make.make)
from . import mat2cell as _m_mat2cell
singfun.mat2cell = _m_mat2cell.mat2cell
from . import max as _m_max
singfun.max = _m_max.max
from . import min as _m_min
singfun.min = _m_min.min
from . import minandmax as _m_minandmax
singfun.minandmax = _m_minandmax.minandmax
from . import minus as _m_minus
singfun.minus = _m_minus.minus
from . import mldivide as _m_mldivide
singfun.mldivide = _m_mldivide.mldivide
from . import mrdivide as _m_mrdivide
singfun.mrdivide = _m_mrdivide.mrdivide
from . import mtimes as _m_mtimes
singfun.mtimes = _m_mtimes.mtimes
from . import normest as _m_normest
singfun.normest = _m_normest.normest
from . import not_ as _m_not_
singfun.not_ = _m_not_.not_
from . import or_ as _m_or_
singfun.or_ = _m_or_.or_
from . import plus as _m_plus
singfun.plus = _m_plus.plus
from . import poly as _m_poly
singfun.poly = _m_poly.poly
from . import power as _m_power
singfun.power = _m_power.power
from . import qr as _m_qr
singfun.qr = _m_qr.qr
from . import rdivide as _m_rdivide
singfun.rdivide = _m_rdivide.rdivide
from . import real as _m_real
singfun.real = _m_real.real
from . import replaceBoundaryRoots as _m_replaceBoundaryRoots
singfun.replaceBoundaryRoots = _m_replaceBoundaryRoots.replaceBoundaryRoots
from . import restrict as _m_restrict
singfun.restrict = _m_restrict.restrict
from . import roots as _m_roots
singfun.roots = _m_roots.roots
from . import sample as _m_sample
singfun.sample = _m_sample.sample
from . import sign as _m_sign
singfun.sign = _m_sign.sign
from . import simplify as _m_simplify
singfun.simplify = _m_simplify.simplify
from . import simplifyExponents as _m_simplifyExponents
singfun.simplifyExponents = _m_simplifyExponents.simplifyExponents
from . import singFun2SmoothFun as _m_singFun2SmoothFun
singfun.singFun2SmoothFun = _m_singFun2SmoothFun.singFun2SmoothFun
from . import size as _m_size
singfun.size = _m_size.size
from . import smoothFun2SingFun as _m_smoothFun2SingFun
singfun.smoothFun2SingFun = staticmethod(_m_smoothFun2SingFun.smoothFun2SingFun)
from . import sum as _m_sum
singfun.sum = _m_sum.sum
from . import times as _m_times
singfun.times = _m_times.times
from . import transpose as _m_transpose
singfun.transpose = _m_transpose.transpose
from . import uminus as _m_uminus
singfun.uminus = _m_uminus.uminus
from . import uplus as _m_uplus
singfun.uplus = _m_uplus.uplus
from . import zeroSingFun as _m_zeroSingFun
singfun.zeroSingFun = staticmethod(_m_zeroSingFun.zeroSingFun)

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return singfun.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return singfun.plus(other, self)
singfun.__add__ = _dunder_add
singfun.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return singfun.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return singfun.minus(other, self)
singfun.__sub__ = _dunder_sub
singfun.__rsub__ = _dunder_rsub
singfun.__neg__ = lambda self: singfun.uminus(self)
singfun.__pos__ = lambda self: singfun.uplus(self)
def _dunder_mul(self: Any, other: Any) -> Any:
    if isinstance(other, singfun):
        return singfun.times(self, other)
    return singfun.mtimes(self, other)
def _dunder_rmul(self: Any, other: Any) -> Any:
    return singfun.mtimes(other, self)
singfun.__mul__ = _dunder_mul
singfun.__rmul__ = _dunder_rmul
singfun.__matmul__ = lambda self, other: singfun.mtimes(self, other)
def _dunder_truediv(self: Any, other: Any) -> Any:
    if isinstance(other, singfun):
        return singfun.rdivide(self, other)
    return singfun.mrdivide(self, other)
def _dunder_rtruediv(self: Any, other: Any) -> Any:
    return singfun.rdivide(other, self)
singfun.__truediv__ = _dunder_truediv
singfun.__rtruediv__ = _dunder_rtruediv
singfun.__mldivide__ = lambda self, other: singfun.mldivide(self, other)
singfun.__pow__ = lambda self, other: singfun.power(self, other)
singfun.__rpow__ = lambda self, other: singfun.power(other, self)
singfun.__call__ = lambda self, *args: singfun.feval(self, *args)
singfun.__len__ = lambda self: int(ml.ml_scalar(singfun.length(self)))
