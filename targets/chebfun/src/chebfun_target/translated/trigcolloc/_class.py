"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigcolloc/trigcolloc.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated.valsDiscretization._class import valsDiscretization as valsDiscretization
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class trigcolloc(valsDiscretization):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'trigcolloc'):
            return getattr(_arg0_cls, 'trigcolloc')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(disc: Any, *_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        disc = valsDiscretization._matlab_ctor(disc, *(varargin[0] if varargin else ()))
        disc = ml.ml_setfield(disc, 'dimAdjust', 0)
        disc = ml.ml_setfield(disc, 'projOrder', 0)
        return disc

    @staticmethod
    def returnTech() -> Any:
        tech = ml.ml_empty()
        tech = trigtech
        return tech

# --- Bound standalone @ClassName/*.m methods ---
from . import cumsum as _m_cumsum
trigcolloc.cumsum = _m_cumsum.cumsum
from . import cumsummat as _m_cumsummat
trigcolloc.cumsummat = staticmethod(_m_cumsummat.cumsummat)
from . import diff as _m_diff
trigcolloc.diff = _m_diff.diff
from . import diffmat as _m_diffmat
trigcolloc.diffmat = staticmethod(_m_diffmat.diffmat)
from . import equationPoints as _m_equationPoints
trigcolloc.equationPoints = _m_equationPoints.equationPoints
from . import fred as _m_fred
trigcolloc.fred = _m_fred.fred
from . import functionPoints as _m_functionPoints
trigcolloc.functionPoints = _m_functionPoints.functionPoints
from . import getExpmDimAdjust as _m_getExpmDimAdjust
trigcolloc.getExpmDimAdjust = staticmethod(_m_getExpmDimAdjust.getExpmDimAdjust)
from . import reduce as _m_reduce
trigcolloc.reduce = _m_reduce.reduce
from . import sum as _m_sum
trigcolloc.sum = _m_sum.sum
from . import toFunctionIn as _m_toFunctionIn
trigcolloc.toFunctionIn = _m_toFunctionIn.toFunctionIn
from . import toFunctionOut as _m_toFunctionOut
trigcolloc.toFunctionOut = _m_toFunctionOut.toFunctionOut
from . import toValues as _m_toValues
trigcolloc.toValues = _m_toValues.toValues
from . import volt as _m_volt
trigcolloc.volt = _m_volt.volt
