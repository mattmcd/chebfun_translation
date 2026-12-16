"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@onefun/onefun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')
smoothfun = LazySymbol('chebfun_target.translated.smoothfun._class', 'smoothfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class onefun(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return obj

    @staticmethod
    def constructor(op: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (op, data, pref) if _a is not _UNSET])
        obj = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            op = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(data)))):
            data = ml.struct()
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(pref)))):
            pref = chebfunpref()
        else:
            pref = chebfunpref(pref)
        if ml.ml_bool(ml.isa(op, 'onefun')):
            obj = op
        elif ml.ml_bool((ml.ml_bool(ml.ml_getfield(pref, 'blowup')) or ml.ml_bool((ml.ml_bool(ml.isfield(data, 'exponents')) and ml.ml_bool(ml.any(ml.ml_getfield(data, 'exponents'))))))):
            obj = singfun(op, data, pref)
            if ml.ml_bool(ml.ml_dispatch('issmooth', obj)):
                obj = ml.ml_getfield(obj, 'smoothPart')
        else:
            obj = smoothfun.constructor(op, data, pref)
        return obj

# --- Bound standalone @ClassName/*.m methods ---
from . import lval as _m_lval
onefun.lval = _m_lval.lval
from . import rval as _m_rval
onefun.rval = _m_rval.rval
