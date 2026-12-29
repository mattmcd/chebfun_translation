"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@unbndfun/unbndfun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated.classicfun._class import classicfun as classicfun
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
onefun = LazySymbol('chebfun_target.translated.onefun._class', 'onefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class unbndfun(classicfun):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'unbndfun'):
            return getattr(_arg0_cls, 'unbndfun')(*args)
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
            ml.error('CHEBFUN:UNBNDFUN:unbndfun:domain', ml.ml_horzcat('Domain argument should be a row vector with two ', 'entries in increasing order.'))
        elif ml.ml_bool(ml.ml_not(ml.any(ml.isinf(ml.ml_getfield(data, 'domain'))))):
            ml.error('CHEBFUN:UNBNDFUN:unbndfun:boundedDomain', 'Domain argument should be unbounded.')
        unbndmap = unbndfun.createMap(ml.ml_getfield(data, 'domain'))
        if ml.ml_bool(ml.isa(op, 'function_handle')):
            op = (lambda op=op, unbndmap=unbndmap: (lambda x: ml.ml_get(op, ml.ml_get(ml.ml_getfield(unbndmap, 'For', False), x))))()
        elif ml.ml_bool(ml.isnumeric(op)):
            if ml.ml_bool(ml.ml_not(ml.any(ml.ml_get(op, ml.ML_COLON)))):
                op = (lambda op=op: (lambda x: ml.zeros(ml.length(x), ml.size(op, 2))))()
            else:
                ml.error('CHEBFUN:UNBNDFUN:unbndfun:inputValues', ml.ml_horzcat('UNBNDFUN does not support non-zero construction ', 'from values.'))
        if ml.ml_bool(ml.isempty(ml.ml_getfield(data, 'exponents'))):
            lVal = ml.feval(op, ml.ml_neg(1))
            rVal = ml.feval(op, 1)
            if ml.ml_bool(ml.any(ml.isinf(ml.ml_horzcat(lVal, rVal)))):
                pref = ml.ml_setfield(pref, 'blowup', ml.true)
                singType = ml.ml_getfield(ml.ml_getfield(pref, 'blowupPrefs'), 'defaultSingType')
                data = ml.ml_setfield(data, 'singType', ml.ml_cell((singType, singType)))
        else:
            ind = ml.isinf(ml.ml_getfield(data, 'domain'))
            pref = ml.ml_setfield(pref, 'blowup', ml.true)
            _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(data, 'exponents'), ml.ml_neg(ml.ml_get(ml.ml_getfield(data, 'exponents', False), ind)), ind)
            data = ml.ml_setfield(data, 'exponents', _nested_tmp)
        obj = ml.ml_setfield(obj, 'onefun', onefun.constructor(op, data, pref))
        obj = ml.ml_setfield(obj, 'domain', ml.ml_getfield(data, 'domain'))
        obj = ml.ml_setfield(obj, 'mapping', unbndmap)
        return obj


def parseDataInputs(data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    if data is not _UNSET:
        data = ml.ml_copy(data)
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isfield(data, 'domain'))) or ml.ml_bool(ml.isempty(ml.ml_getfield(data, 'domain'))))):
        data = ml.ml_setfield(data, 'domain', ml.ml_getfield(pref, 'domain'))
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isfield(data, 'hscale'))) or ml.ml_bool(ml.isempty(ml.ml_getfield(data, 'hscale'))))):
        data = ml.ml_setfield(data, 'hscale', 1)
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isfield(data, 'exponents'))) or ml.ml_bool(ml.isempty(ml.ml_getfield(data, 'exponents'))))):
        data = ml.ml_setfield(data, 'exponents', ml.ml_empty())
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isfield(data, 'singType'))) or ml.ml_bool(ml.isempty(ml.ml_getfield(data, 'singType'))))):
        data = ml.ml_setfield(data, 'singType', ml.ml_empty())
    return data

# --- Bound standalone @ClassName/*.m methods ---
from . import changeMap as _m_changeMap
unbndfun.changeMap = _m_changeMap.changeMap
from . import compose as _m_compose
unbndfun.compose = _m_compose.compose
from . import createMap as _m_createMap
unbndfun.createMap = staticmethod(_m_createMap.createMap)
from . import cumsum as _m_cumsum
unbndfun.cumsum = _m_cumsum.cumsum
from . import diff as _m_diff
unbndfun.diff = _m_diff.diff
from . import feval as _m_feval
unbndfun.feval = _m_feval.feval
from . import flipud as _m_flipud
unbndfun.flipud = _m_flipud.flipud
from . import fracInt as _m_fracInt
unbndfun.fracInt = _m_fracInt.fracInt
from . import innerProduct as _m_innerProduct
unbndfun.innerProduct = _m_innerProduct.innerProduct
from . import make as _m_make
unbndfun.make = staticmethod(_m_make.make)
from . import mldivide as _m_mldivide
unbndfun.mldivide = _m_mldivide.mldivide
from . import mrdivide as _m_mrdivide
unbndfun.mrdivide = _m_mrdivide.mrdivide
from . import poly as _m_poly
unbndfun.poly = _m_poly.poly
from . import qr as _m_qr
unbndfun.qr = _m_qr.qr
from . import restrict as _m_restrict
unbndfun.restrict = _m_restrict.restrict
from . import roots as _m_roots
unbndfun.roots = _m_roots.roots
from . import sum as _m_sum
unbndfun.sum = _m_sum.sum

# --- Auto-wired Python operator dunders ---
unbndfun.__truediv__ = lambda self, other: unbndfun.mrdivide(self, other)
unbndfun.__mldivide__ = lambda self, other: unbndfun.mldivide(self, other)
unbndfun.__call__ = lambda self, *args: unbndfun.feval(self, *args)
