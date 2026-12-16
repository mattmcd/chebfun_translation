"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@classicfun/classicfun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated.fun._class import fun as fun
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
unbndfun = LazySymbol('chebfun_target.translated.unbndfun._class', 'unbndfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class classicfun(fun):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.domain = ml.ml_empty()
        obj.mapping = ml.ml_empty()
        obj.onefun = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return obj

    @staticmethod
    def constructor(op: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (op, data, pref) if _a is not _UNSET])
        obj = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 1)):
            op = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(data)))):
            data = ml.struct()
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(pref)))):
            pref = chebfunpref()
        else:
            pref = chebfunpref(pref)
        data = parseDataInputs(data, pref)
        if ml.ml_bool(ml.ml_not(ml.any(ml.isinf(ml.ml_getfield(data, 'domain'))))):
            obj = bndfun(op, data, pref)
        else:
            obj = unbndfun(op, data, pref)
        return obj

    def isPeriodicTech(f: Any) -> Any:
        out = ml.ml_empty()
        out = ml.ml_dispatch('isPeriodicTech', ml.ml_getfield(f, 'onefun'))
        return out


def parseDataInputs(data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    if data is not _UNSET:
        data = ml.ml_copy(data)
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isfield(data, 'domain'))) or ml.ml_bool(ml.isempty(ml.ml_getfield(data, 'domain'))))):
        data = ml.ml_setfield(data, 'domain', ml.ml_getfield(pref, 'domain'))
    return data

# --- Bound standalone @ClassName/*.m methods ---
from . import abs as _m_abs
classicfun.abs = _m_abs.abs
from . import and_ as _m_and_
classicfun.and_ = _m_and_.and_
from . import any as _m_any
classicfun.any = _m_any.any
from . import assignColumns as _m_assignColumns
classicfun.assignColumns = _m_assignColumns.assignColumns
from . import chebcoeffs as _m_chebcoeffs
classicfun.chebcoeffs = _m_chebcoeffs.chebcoeffs
from . import conj as _m_conj
classicfun.conj = _m_conj.conj
from . import ctranspose as _m_ctranspose
classicfun.ctranspose = _m_ctranspose.ctranspose
from . import dispData as _m_dispData
classicfun.dispData = _m_dispData.dispData
from . import extractColumns as _m_extractColumns
classicfun.extractColumns = _m_extractColumns.extractColumns
from . import fix as _m_fix
classicfun.fix = _m_fix.fix
from . import fliplr as _m_fliplr
classicfun.fliplr = _m_fliplr.fliplr
from . import floor as _m_floor
classicfun.floor = _m_floor.floor
from . import get as _m_get
classicfun.get = _m_get.get
from . import horzcat as _m_horzcat
classicfun.horzcat = _m_horzcat.horzcat
from . import imag as _m_imag
classicfun.imag = _m_imag.imag
from . import isdelta as _m_isdelta
classicfun.isdelta = _m_isdelta.isdelta
from . import isempty as _m_isempty
classicfun.isempty = _m_isempty.isempty
from . import isequal as _m_isequal
classicfun.isequal = _m_isequal.isequal
from . import isfinite as _m_isfinite
classicfun.isfinite = _m_isfinite.isfinite
from . import isinf as _m_isinf
classicfun.isinf = _m_isinf.isinf
from . import isnan as _m_isnan
classicfun.isnan = _m_isnan.isnan
from . import isreal as _m_isreal
classicfun.isreal = _m_isreal.isreal
from . import issing as _m_issing
classicfun.issing = _m_issing.issing
from . import iszero as _m_iszero
classicfun.iszero = _m_iszero.iszero
from . import length as _m_length
classicfun.length = _m_length.length
from . import logical as _m_logical
classicfun.logical = _m_logical.logical
from . import lval as _m_lval
classicfun.lval = _m_lval.lval
from . import mat2cell as _m_mat2cell
classicfun.mat2cell = _m_mat2cell.mat2cell
from . import max as _m_max
classicfun.max = _m_max.max
from . import min as _m_min
classicfun.min = _m_min.min
from . import minandmax as _m_minandmax
classicfun.minandmax = _m_minandmax.minandmax
from . import minus as _m_minus
classicfun.minus = _m_minus.minus
from . import mtimes as _m_mtimes
classicfun.mtimes = _m_mtimes.mtimes
from . import normest as _m_normest
classicfun.normest = _m_normest.normest
from . import not_ as _m_not_
classicfun.not_ = _m_not_.not_
from . import or_ as _m_or_
classicfun.or_ = _m_or_.or_
from . import plus as _m_plus
classicfun.plus = _m_plus.plus
from . import polyfit as _m_polyfit
classicfun.polyfit = _m_polyfit.polyfit
from . import power as _m_power
classicfun.power = _m_power.power
from . import rdivide as _m_rdivide
classicfun.rdivide = _m_rdivide.rdivide
from . import real as _m_real
classicfun.real = _m_real.real
from . import removeDeltas as _m_removeDeltas
classicfun.removeDeltas = _m_removeDeltas.removeDeltas
from . import roots as _m_roots
classicfun.roots = _m_roots.roots
from . import round as _m_round
classicfun.round = _m_round.round
from . import rval as _m_rval
classicfun.rval = _m_rval.rval
from . import sample as _m_sample
classicfun.sample = _m_sample.sample
from . import sign as _m_sign
classicfun.sign = _m_sign.sign
from . import simplify as _m_simplify
classicfun.simplify = _m_simplify.simplify
from . import size as _m_size
classicfun.size = _m_size.size
from . import times as _m_times
classicfun.times = _m_times.times
from . import transpose as _m_transpose
classicfun.transpose = _m_transpose.transpose
from . import trigcoeffs as _m_trigcoeffs
classicfun.trigcoeffs = _m_trigcoeffs.trigcoeffs
from . import truncCoeffs as _m_truncCoeffs
classicfun.truncCoeffs = _m_truncCoeffs.truncCoeffs
from . import uminus as _m_uminus
classicfun.uminus = _m_uminus.uminus
from . import uplus as _m_uplus
classicfun.uplus = _m_uplus.uplus

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return classicfun.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return classicfun.plus(other, self)
classicfun.__add__ = _dunder_add
classicfun.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return classicfun.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return classicfun.minus(other, self)
classicfun.__sub__ = _dunder_sub
classicfun.__rsub__ = _dunder_rsub
classicfun.__neg__ = lambda self: classicfun.uminus(self)
classicfun.__pos__ = lambda self: classicfun.uplus(self)
def _dunder_mul(self: Any, other: Any) -> Any:
    if isinstance(other, classicfun):
        return classicfun.times(self, other)
    return classicfun.mtimes(self, other)
def _dunder_rmul(self: Any, other: Any) -> Any:
    return classicfun.mtimes(other, self)
classicfun.__mul__ = _dunder_mul
classicfun.__rmul__ = _dunder_rmul
classicfun.__matmul__ = lambda self, other: classicfun.mtimes(self, other)
def _dunder_truediv(self: Any, other: Any) -> Any:
    return classicfun.rdivide(self, other)
def _dunder_rtruediv(self: Any, other: Any) -> Any:
    return classicfun.rdivide(other, self)
classicfun.__truediv__ = _dunder_truediv
classicfun.__rtruediv__ = _dunder_rtruediv
classicfun.__pow__ = lambda self, other: classicfun.power(self, other)
classicfun.__rpow__ = lambda self, other: classicfun.power(other, self)
classicfun.__len__ = lambda self: int(ml.ml_scalar(classicfun.length(self)))
