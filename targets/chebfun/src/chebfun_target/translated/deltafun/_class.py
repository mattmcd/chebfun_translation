"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/deltafun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated.fun._class import fun as fun
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
classicfun = LazySymbol('chebfun_target.translated.classicfun._class', 'classicfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class deltafun(fun):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.funPart = ml.ml_empty()
        obj.deltaMag = ml.ml_empty()
        obj.deltaLoc = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'deltafun'):
            return getattr(_arg0_cls, 'deltafun')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(obj: Any, op: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (op, data, pref) if _a is not _UNSET])
        if ml.ml_bool((ml.ml_bool(ml.ml_le(_nargin, 0)) or ml.ml_bool(ml.isempty(op)))):
            obj = ml.ml_setfield(obj, 'funPart', ml.ml_empty())
            obj = ml.ml_setfield(obj, 'deltaMag', ml.ml_empty())
            obj = ml.ml_setfield(obj, 'deltaLoc', ml.ml_empty())
            return obj
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(data)))):
            data = ml.struct()
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(pref)))):
            pref = chebfunpref()
        else:
            pref = chebfunpref(pref)
        data = parseDataInputs(data, pref)
        if ml.ml_bool(ml.isa(op, 'deltafun')):
            obj = op
            return obj
        if ml.ml_bool(ml.ml_not(ml.isa(op, 'classicfun'))):
            op = classicfun.constructor(op, data, pref)
        obj = ml.ml_setfield(obj, 'funPart', op)
        if ml.ml_bool((ml.ml_bool(ml.isempty(ml.ml_getfield(data, 'deltaMag'))) or ml.ml_bool(ml.isempty(ml.ml_getfield(data, 'deltaLoc'))))):
            if ml.ml_bool(ml.xor(ml.isempty(ml.ml_getfield(data, 'deltaMag')), ml.isempty(ml.ml_getfield(data, 'deltaLoc')))):
                ml.warning('CHEBFUN:DELTAFUN:inconsistentData', 'Inconsistent deltaLoc and deltaMag.')
            obj = ml.ml_setfield(obj, 'deltaMag', ml.ml_empty())
            obj = ml.ml_setfield(obj, 'deltaLoc', ml.ml_empty())
            return obj
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(data, 'deltaLoc')))):
            if ml.ml_bool(ml.ml_gt(ml.min(ml.size(ml.ml_getfield(data, 'deltaLoc'))), 1)):
                ml.error('CHEBFUN:DELTAFUN:deltafun:dim', 'deltaLoc should be a vector.')
            data = ml.ml_setfield(data, 'deltaLoc', ml.ml_transpose(ml.ml_get(ml.ml_getfield(data, 'deltaLoc', False), ml.ML_COLON)))
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(data, 'deltaMag')))) and ml.ml_bool(ml.ml_ne(ml.size(ml.ml_getfield(data, 'deltaMag'), 2), ml.length(ml.ml_getfield(data, 'deltaLoc')))))):
            ml.error('CHEBFUN:DELTAFUN:deltafun:dim', ml.ml_horzcat('Impulse matrix (deltaMag) should have the same number', ' of columns as locations (deltaLoc).'))
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(data, 'deltaLoc')))) and ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(obj, 'funPart')))))):
            dom = ml.ml_getfield(ml.ml_getfield(obj, 'funPart'), 'domain')
            if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.max(ml.ml_getfield(data, 'deltaLoc')), ml.ml_get(dom, 2))) or ml.ml_bool(ml.ml_lt(ml.min(ml.ml_getfield(data, 'deltaLoc')), ml.ml_get(dom, 1))))):
                ml.error('CHEBFUN:DELTAFUN:deltafun:domain', 'Location of a delta fun is outside the domain.')
        obj = ml.ml_setfield(obj, 'deltaMag', ml.ml_getfield(data, 'deltaMag'))
        obj = ml.ml_setfield(obj, 'deltaLoc', ml.ml_getfield(data, 'deltaLoc'))
        obj = ml.ml_dispatch('simplifyDeltas', obj, pref)
        if ml.ml_bool(ml.ml_not(ml.isa(obj, 'deltafun'))):
            obj = deltafun(obj)
        return obj

    def isPeriodicTech(f: Any) -> Any:
        out = ml.ml_empty()
        out = ml.ml_dispatch('isPeriodicTech', ml.ml_getfield(f, 'funPart'))
        return out


def parseDataInputs(data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    if data is not _UNSET:
        data = ml.ml_copy(data)
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isfield(data, 'deltaMag'))) or ml.ml_bool(ml.isempty(ml.ml_getfield(data, 'deltaMag'))))):
        data = ml.ml_setfield(data, 'deltaMag', ml.ml_empty())
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isfield(data, 'deltaLoc'))) or ml.ml_bool(ml.isempty(ml.ml_getfield(data, 'deltaLoc'))))):
        data = ml.ml_setfield(data, 'deltaLoc', ml.ml_empty())
    return data

# --- Bound standalone @ClassName/*.m methods ---
from . import abs as _m_abs
deltafun.abs = _m_abs.abs
from . import anyDelta as _m_anyDelta
deltafun.anyDelta = _m_anyDelta.anyDelta
from . import changeMap as _m_changeMap
deltafun.changeMap = _m_changeMap.changeMap
from . import chebcoeffs as _m_chebcoeffs
deltafun.chebcoeffs = _m_chebcoeffs.chebcoeffs
from . import cleanColumns as _m_cleanColumns
deltafun.cleanColumns = staticmethod(_m_cleanColumns.cleanColumns)
from . import cleanRows as _m_cleanRows
deltafun.cleanRows = staticmethod(_m_cleanRows.cleanRows)
from . import compose as _m_compose
deltafun.compose = _m_compose.compose
from . import conj as _m_conj
deltafun.conj = _m_conj.conj
from . import conv as _m_conv
deltafun.conv = _m_conv.conv
from . import ctranspose as _m_ctranspose
deltafun.ctranspose = _m_ctranspose.ctranspose
from . import cumsum as _m_cumsum
deltafun.cumsum = _m_cumsum.cumsum
from . import diff as _m_diff
deltafun.diff = _m_diff.diff
from . import dispData as _m_dispData
deltafun.dispData = _m_dispData.dispData
from . import domain as _m_domain
deltafun.domain = _m_domain.domain
from . import feval as _m_feval
deltafun.feval = _m_feval.feval
from . import fliplr as _m_fliplr
deltafun.fliplr = _m_fliplr.fliplr
from . import flipud as _m_flipud
deltafun.flipud = _m_flipud.flipud
from . import get as _m_get
deltafun.get = _m_get.get
from . import imag as _m_imag
deltafun.imag = _m_imag.imag
from . import innerProduct as _m_innerProduct
deltafun.innerProduct = _m_innerProduct.innerProduct
from . import isdelta as _m_isdelta
deltafun.isdelta = _m_isdelta.isdelta
from . import isempty as _m_isempty
deltafun.isempty = _m_isempty.isempty
from . import isequal as _m_isequal
deltafun.isequal = _m_isequal.isequal
from . import isfinite as _m_isfinite
deltafun.isfinite = _m_isfinite.isfinite
from . import isinf as _m_isinf
deltafun.isinf = _m_isinf.isinf
from . import isnan as _m_isnan
deltafun.isnan = _m_isnan.isnan
from . import isreal as _m_isreal
deltafun.isreal = _m_isreal.isreal
from . import issing as _m_issing
deltafun.issing = _m_issing.issing
from . import iszero as _m_iszero
deltafun.iszero = _m_iszero.iszero
from . import ldivide as _m_ldivide
deltafun.ldivide = _m_ldivide.ldivide
from . import length as _m_length
deltafun.length = _m_length.length
from . import lval as _m_lval
deltafun.lval = _m_lval.lval
from . import make as _m_make
deltafun.make = staticmethod(_m_make.make)
from . import mat2cell as _m_mat2cell
deltafun.mat2cell = _m_mat2cell.mat2cell
from . import max as _m_max
deltafun.max = _m_max.max
from . import mergeColumns as _m_mergeColumns
deltafun.mergeColumns = staticmethod(_m_mergeColumns.mergeColumns)
from . import mergeDeltas as _m_mergeDeltas
deltafun.mergeDeltas = staticmethod(_m_mergeDeltas.mergeDeltas)
from . import min as _m_min
deltafun.min = _m_min.min
from . import minandmax as _m_minandmax
deltafun.minandmax = _m_minandmax.minandmax
from . import minus as _m_minus
deltafun.minus = _m_minus.minus
from . import mrdivide as _m_mrdivide
deltafun.mrdivide = _m_mrdivide.mrdivide
from . import mtimes as _m_mtimes
deltafun.mtimes = _m_mtimes.mtimes
from . import normest as _m_normest
deltafun.normest = _m_normest.normest
from . import numIntersect as _m_numIntersect
deltafun.numIntersect = staticmethod(_m_numIntersect.numIntersect)
from . import plus as _m_plus
deltafun.plus = _m_plus.plus
from . import rdivide as _m_rdivide
deltafun.rdivide = _m_rdivide.rdivide
from . import real as _m_real
deltafun.real = _m_real.real
from . import removeDeltas as _m_removeDeltas
deltafun.removeDeltas = _m_removeDeltas.removeDeltas
from . import restrict as _m_restrict
deltafun.restrict = _m_restrict.restrict
from . import roots as _m_roots
deltafun.roots = _m_roots.roots
from . import rval as _m_rval
deltafun.rval = _m_rval.rval
from . import sameDeltaLocs as _m_sameDeltaLocs
deltafun.sameDeltaLocs = _m_sameDeltaLocs.sameDeltaLocs
from . import sample as _m_sample
deltafun.sample = _m_sample.sample
from . import simplify as _m_simplify
deltafun.simplify = _m_simplify.simplify
from . import simplifyDeltas as _m_simplifyDeltas
deltafun.simplifyDeltas = _m_simplifyDeltas.simplifyDeltas
from . import size as _m_size
deltafun.size = _m_size.size
from . import subsref as _m_subsref
deltafun.subsref = _m_subsref.subsref
from . import sum as _m_sum
deltafun.sum = _m_sum.sum
from . import times as _m_times
deltafun.times = _m_times.times
from . import transferDeltas as _m_transferDeltas
deltafun.transferDeltas = _m_transferDeltas.transferDeltas
from . import transpose as _m_transpose
deltafun.transpose = _m_transpose.transpose
from . import uminus as _m_uminus
deltafun.uminus = _m_uminus.uminus
from . import uplus as _m_uplus
deltafun.uplus = _m_uplus.uplus
from . import zeroDeltaFun as _m_zeroDeltaFun
deltafun.zeroDeltaFun = staticmethod(_m_zeroDeltaFun.zeroDeltaFun)

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return deltafun.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return deltafun.plus(other, self)
deltafun.__add__ = _dunder_add
deltafun.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return deltafun.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return deltafun.minus(other, self)
deltafun.__sub__ = _dunder_sub
deltafun.__rsub__ = _dunder_rsub
deltafun.__neg__ = lambda self: deltafun.uminus(self)
deltafun.__pos__ = lambda self: deltafun.uplus(self)
def _dunder_mul(self: Any, other: Any) -> Any:
    if isinstance(other, deltafun):
        return deltafun.times(self, other)
    return deltafun.mtimes(self, other)
def _dunder_rmul(self: Any, other: Any) -> Any:
    return deltafun.mtimes(other, self)
deltafun.__mul__ = _dunder_mul
deltafun.__rmul__ = _dunder_rmul
deltafun.__matmul__ = lambda self, other: deltafun.mtimes(self, other)
def _dunder_truediv(self: Any, other: Any) -> Any:
    if isinstance(other, deltafun):
        return deltafun.rdivide(self, other)
    return deltafun.mrdivide(self, other)
def _dunder_rtruediv(self: Any, other: Any) -> Any:
    return deltafun.rdivide(other, self)
deltafun.__truediv__ = _dunder_truediv
deltafun.__rtruediv__ = _dunder_rtruediv
deltafun.__call__ = lambda self, *args: deltafun.feval(self, *args)
deltafun.__len__ = lambda self: int(ml.ml_scalar(deltafun.length(self)))
