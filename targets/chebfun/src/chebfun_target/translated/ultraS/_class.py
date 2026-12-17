"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ultraS/ultraS.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated.coeffsDiscretization._class import coeffsDiscretization as coeffsDiscretization
from chebfun_target.translated._lazy import LazySymbol
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class ultraS(coeffsDiscretization):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.coeffs = ml.ml_empty()
        obj.outputSpace = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'ultraS'):
            return getattr(_arg0_cls, 'ultraS')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(disc: Any, *_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        disc = coeffsDiscretization._matlab_ctor(disc, *(varargin[0] if varargin else ()))
        return disc

    @staticmethod
    def returnTech() -> Any:
        tech = ml.ml_empty()
        tech = chebtech2
        return tech

# --- Bound standalone @ClassName/*.m methods ---
from . import convert as _m_convert
ultraS.convert = _m_convert.convert
from . import convertmat as _m_convertmat
ultraS.convertmat = staticmethod(_m_convertmat.convertmat)
from . import diff as _m_diff
ultraS.diff = _m_diff.diff
from . import diffmat as _m_diffmat
ultraS.diffmat = staticmethod(_m_diffmat.diffmat)
from . import getExpmDimAdjust as _m_getExpmDimAdjust
ultraS.getExpmDimAdjust = staticmethod(_m_getExpmDimAdjust.getExpmDimAdjust)
from . import mult as _m_mult
ultraS.mult = _m_mult.mult
from . import multmat as _m_multmat
ultraS.multmat = staticmethod(_m_multmat.multmat)
from . import quasi2diffmat as _m_quasi2diffmat
ultraS.quasi2diffmat = _m_quasi2diffmat.quasi2diffmat
from . import reduce as _m_reduce
ultraS.reduce = _m_reduce.reduce
from . import rhs as _m_rhs
ultraS.rhs = _m_rhs.rhs
from . import spconvert as _m_spconvert
ultraS.spconvert = staticmethod(_m_spconvert.spconvert)
from . import sphankel as _m_sphankel
ultraS.sphankel = staticmethod(_m_sphankel.sphankel)
from . import toFunctionIn as _m_toFunctionIn
ultraS.toFunctionIn = _m_toFunctionIn.toFunctionIn
from . import toFunctionOut as _m_toFunctionOut
ultraS.toFunctionOut = _m_toFunctionOut.toFunctionOut
from . import toValues as _m_toValues
ultraS.toValues = _m_toValues.toValues
