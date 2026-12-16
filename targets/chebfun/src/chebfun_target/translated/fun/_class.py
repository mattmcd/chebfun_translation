"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@fun/fun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
classicfun = LazySymbol('chebfun_target.translated.classicfun._class', 'classicfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class fun(ml.MatlabObject):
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
        if ml.ml_bool(ml.ml_lt(_nargin, 1)):
            op = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(data)))):
            data = ml.struct()
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(pref)))):
            pref = chebfunpref()
        else:
            pref = chebfunpref(pref)
        if ml.ml_bool(ml.isa(op, 'fun')):
            obj = op
        else:
            obj = classicfun.constructor(op, data, pref)
        return obj

# --- Bound standalone @ClassName/*.m methods ---
from . import detectEdge as _m_detectEdge
fun.detectEdge = staticmethod(_m_detectEdge.detectEdge)
from . import extractBoundaryRoots as _m_extractBoundaryRoots
fun.extractBoundaryRoots = _m_extractBoundaryRoots.extractBoundaryRoots
from . import issmooth as _m_issmooth
fun.issmooth = _m_issmooth.issmooth
from . import isunbnd as _m_isunbnd
fun.isunbnd = _m_isunbnd.isunbnd
from . import jaccoeffs as _m_jaccoeffs
fun.jaccoeffs = _m_jaccoeffs.jaccoeffs
from . import legcoeffs as _m_legcoeffs
fun.legcoeffs = _m_legcoeffs.legcoeffs
from . import merge as _m_merge
fun.merge = _m_merge.merge
from . import normest as _m_normest
fun.normest = _m_normest.normest
