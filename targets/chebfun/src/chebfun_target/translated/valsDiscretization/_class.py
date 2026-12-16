"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@valsDiscretization/valsDiscretization.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated.opDiscretization._class import opDiscretization as opDiscretization
from chebfun_target.translated._lazy import LazySymbol
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class valsDiscretization(opDiscretization):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.mldivideData = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'valsDiscretization'):
            return getattr(_arg0_cls, 'valsDiscretization')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(disc: Any, source: Any = _UNSET, dimension: Any = _UNSET, domain: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (source, dimension, domain) if _a is not _UNSET])
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 0)) or ml.ml_bool(ml.isempty(source)))):
            return disc
        disc = ml.ml_setfield(disc, 'source', source)
        disc = ml.ml_setfield(disc, 'domain', ml.ml_getfield(source, 'domain'))
        disc = ml.ml_setfield(disc, 'dimAdjust', valsDiscretization.getDimAdjust(source))
        disc = ml.ml_setfield(disc, 'projOrder', valsDiscretization.getProjOrder(source))
        if ml.ml_bool(ml.ml_gt(_nargin, 1)):
            disc = ml.ml_setfield(disc, 'dimension', dimension)
        if ml.ml_bool(ml.ml_gt(_nargin, 2)):
            disc = ml.ml_setfield(disc, 'domain', domain)
        return disc

    @staticmethod
    def dimensionValues(pref: Any = _UNSET) -> Any:
        dimVals = ml.ml_empty()
        minPow = ml.log2(ml.ml_getfield(pref, 'minDimension'))
        maxPow = ml.log2(ml.ml_getfield(pref, 'maxDimension'))
        if ml.ml_bool(ml.ml_gt(minPow, maxPow)):
            ml.error('CHEBFUN:VALSDISCRETIZATION:valsDiscretization:dimensionValues', ml.ml_horzcat('Minimum discretiation specified is greater than ', 'maximum discretization specified.'))
        if ml.ml_bool(ml.ml_le(maxPow, 9)):
            powVec = ml.ml_colon(minPow, maxPow)
        elif ml.ml_bool(ml.ml_ge(minPow, 9)):
            powVec = ml.ml_colon(minPow, maxPow, 0.5)
        else:
            powVec = ml.ml_horzcat(ml.ml_colon(minPow, 9), ml.ml_colon(9.5, maxPow, 0.5))
        dimVals = ml.round(ml.ml_power(2, powVec))
        return dimVals

# --- Bound standalone @ClassName/*.m methods ---
from . import expm as _m_expm
valsDiscretization.expm = _m_expm.expm
from . import eye as _m_eye
valsDiscretization.eye = _m_eye.eye
from . import instantiate as _m_instantiate
valsDiscretization.instantiate = _m_instantiate.instantiate
from . import isFactored as _m_isFactored
valsDiscretization.isFactored = _m_isFactored.isFactored
from . import mldivide as _m_mldivide
valsDiscretization.mldivide = _m_mldivide.mldivide
from . import mtimes as _m_mtimes
valsDiscretization.mtimes = _m_mtimes.mtimes
from . import mult as _m_mult
valsDiscretization.mult = _m_mult.mult
from . import outer as _m_outer
valsDiscretization.outer = _m_outer.outer
from . import plus as _m_plus
valsDiscretization.plus = _m_plus.plus
from . import points as _m_points
valsDiscretization.points = staticmethod(_m_points.points)
from . import rhs as _m_rhs
valsDiscretization.rhs = _m_rhs.rhs
from . import scale as _m_scale
valsDiscretization.scale = _m_scale.scale
from . import uminus as _m_uminus
valsDiscretization.uminus = _m_uminus.uminus
from . import uplus as _m_uplus
valsDiscretization.uplus = _m_uplus.uplus
from . import zero as _m_zero
valsDiscretization.zero = _m_zero.zero
from . import zeros as _m_zeros
valsDiscretization.zeros = _m_zeros.zeros

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return valsDiscretization.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return valsDiscretization.plus(other, self)
valsDiscretization.__add__ = _dunder_add
valsDiscretization.__radd__ = _dunder_radd
valsDiscretization.__neg__ = lambda self: valsDiscretization.uminus(self)
valsDiscretization.__pos__ = lambda self: valsDiscretization.uplus(self)
valsDiscretization.__mul__ = lambda self, other: valsDiscretization.mtimes(self, other)
valsDiscretization.__rmul__ = lambda self, other: valsDiscretization.mtimes(other, self)
valsDiscretization.__matmul__ = lambda self, other: valsDiscretization.mtimes(self, other)
valsDiscretization.__mldivide__ = lambda self, other: valsDiscretization.mldivide(self, other)
