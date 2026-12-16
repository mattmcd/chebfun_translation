"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebcolloc/chebcolloc.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated.valsDiscretization._class import valsDiscretization as valsDiscretization

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class chebcolloc(valsDiscretization):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'chebcolloc'):
            return getattr(_arg0_cls, 'chebcolloc')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(disc: Any, *_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        disc = valsDiscretization._matlab_ctor(disc, *(varargin[0] if varargin else ()))
        return disc

# --- Bound standalone @ClassName/*.m methods ---
from . import baryDiffMat as _m_baryDiffMat
chebcolloc.baryDiffMat = staticmethod(_m_baryDiffMat.baryDiffMat)
from . import compose as _m_compose
chebcolloc.compose = _m_compose.compose
from . import cumsum as _m_cumsum
chebcolloc.cumsum = _m_cumsum.cumsum
from . import diff as _m_diff
chebcolloc.diff = _m_diff.diff
from . import feval as _m_feval
chebcolloc.feval = _m_feval.feval
from . import fred as _m_fred
chebcolloc.fred = _m_fred.fred
from . import getExpmDimAdjust as _m_getExpmDimAdjust
chebcolloc.getExpmDimAdjust = staticmethod(_m_getExpmDimAdjust.getExpmDimAdjust)
from . import inner as _m_inner
chebcolloc.inner = _m_inner.inner
from . import reduce as _m_reduce
chebcolloc.reduce = _m_reduce.reduce
from . import sum as _m_sum
chebcolloc.sum = _m_sum.sum
from . import volt as _m_volt
chebcolloc.volt = _m_volt.volt

# --- Auto-wired Python operator dunders ---
chebcolloc.__call__ = lambda self, *args: chebcolloc.feval(self, *args)
