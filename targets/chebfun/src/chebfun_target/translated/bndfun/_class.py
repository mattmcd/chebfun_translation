"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@bndfun/bndfun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated.classicfun._class import classicfun as classicfun
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
onefun = LazySymbol('chebfun_target.translated.onefun._class', 'onefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class bndfun(classicfun):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'bndfun'):
            return getattr(_arg0_cls, 'bndfun')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(obj: Any, op: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (op, data, pref) if _a is not _UNSET])
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 1)) or ml.ml_bool(ml.isempty(op)))):
            obj = ml.ml_setfield(obj, 'domain', ml.ml_empty())
            obj = ml.ml_setfield(obj, 'mapping', ml.ml_empty())
            obj = ml.ml_setfield(obj, 'onefun', ml.ml_empty())
            return obj
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(data)))):
            data = ml.struct()
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(pref)))):
            pref = chebfunpref()
        else:
            pref = chebfunpref(pref)
        data = parseDataInputs(data, pref)
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.all(ml.ml_eq(ml.size(ml.ml_getfield(data, 'domain')), ml.ml_horzcat(1, 2))))) or ml.ml_bool(ml.ml_le(ml.diff(ml.ml_getfield(data, 'domain')), 0)))):
            ml.error('CHEBFUN:BNDFUN:bndfun:badDomain', ml.ml_horzcat('Domain argument should be a row vector with two ', 'entries in increasing order.'))
        elif ml.ml_bool(ml.any(ml.isinf(ml.ml_getfield(data, 'domain')))):
            ml.error('CHEBFUN:BNDFUN:bndfun:unboundedDomain', 'Should not encounter unbounded domain in bndfun class.')
        data = ml.ml_setfield(data, 'hscale', ml.ml_mrdivide(ml.ml_getfield(data, 'hscale'), ml.diff(ml.ml_getfield(data, 'domain'))))
        linmap = bndfun.createMap(ml.ml_getfield(data, 'domain'))
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(op, 'function_handle')) and ml.ml_bool(ml.ml_not(ml.all(ml.ml_eq(ml.ml_getfield(data, 'domain'), ml.ml_horzcat(ml.ml_neg(1), 1))))))) and ml.ml_bool(ml.ml_not(ml.isnumeric(op))))):
            op = (lambda linmap=linmap, op=op: (lambda x: ml.ml_get(op, ml.ml_get(ml.ml_getfield(linmap, 'For', False), x))))()
        obj = ml.ml_setfield(obj, 'onefun', onefun.constructor(op, data, pref))
        obj = ml.ml_setfield(obj, 'domain', ml.ml_getfield(data, 'domain'))
        obj = ml.ml_setfield(obj, 'mapping', linmap)
        return obj


def parseDataInputs(data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    if data is not _UNSET:
        data = ml.ml_copy(data)
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isfield(data, 'domain'))) or ml.ml_bool(ml.isempty(ml.ml_getfield(data, 'domain'))))):
        data = ml.ml_setfield(data, 'domain', ml.ml_getfield(pref, 'domain'))
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isfield(data, 'hscale'))) or ml.ml_bool(ml.isempty(ml.ml_getfield(data, 'hscale'))))):
        data = ml.ml_setfield(data, 'hscale', ml.norm(ml.ml_getfield(data, 'domain'), ml.inf))
    return data

# --- Bound standalone @ClassName/*.m methods ---
from . import changeMap as _m_changeMap
bndfun.changeMap = _m_changeMap.changeMap
from . import circconv as _m_circconv
bndfun.circconv = _m_circconv.circconv
from . import compose as _m_compose
bndfun.compose = _m_compose.compose
from . import conv as _m_conv
bndfun.conv = _m_conv.conv
from . import createMap as _m_createMap
bndfun.createMap = staticmethod(_m_createMap.createMap)
from . import cumsum as _m_cumsum
bndfun.cumsum = _m_cumsum.cumsum
from . import diff as _m_diff
bndfun.diff = _m_diff.diff
from . import feval as _m_feval
bndfun.feval = _m_feval.feval
from . import flipud as _m_flipud
bndfun.flipud = _m_flipud.flipud
from . import fracInt as _m_fracInt
bndfun.fracInt = _m_fracInt.fracInt
from . import innerProduct as _m_innerProduct
bndfun.innerProduct = _m_innerProduct.innerProduct
from . import make as _m_make
bndfun.make = staticmethod(_m_make.make)
from . import mldivide as _m_mldivide
bndfun.mldivide = _m_mldivide.mldivide
from . import mrdivide as _m_mrdivide
bndfun.mrdivide = _m_mrdivide.mrdivide
from . import poly as _m_poly
bndfun.poly = _m_poly.poly
from . import qr as _m_qr
bndfun.qr = _m_qr.qr
from . import restrict as _m_restrict
bndfun.restrict = _m_restrict.restrict
from . import sum as _m_sum
bndfun.sum = _m_sum.sum

# --- Auto-wired Python operator dunders ---
bndfun.__truediv__ = lambda self, other: bndfun.mrdivide(self, other)
bndfun.__mldivide__ = lambda self, other: bndfun.mldivide(self, other)
bndfun.__call__ = lambda self, *args: bndfun.feval(self, *args)
