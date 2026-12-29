"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@expinteg/expinteg.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated.spinscheme._class import spinscheme as spinscheme

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class expinteg(spinscheme):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'expinteg'):
            return getattr(_arg0_cls, 'expinteg')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(K: Any, schemeName: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (schemeName,) if _a is not _UNSET])
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            return K
        if ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'abnorsett4'), 1)):
            K = ml.ml_setfield(K, 'order', 4)
            K = ml.ml_setfield(K, 'stages', 1)
            K = ml.ml_setfield(K, 'steps', 4)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'abnorsett5'), 1)):
            K = ml.ml_setfield(K, 'order', 5)
            K = ml.ml_setfield(K, 'stages', 1)
            K = ml.ml_setfield(K, 'steps', 5)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'abnorsett6'), 1)):
            K = ml.ml_setfield(K, 'order', 6)
            K = ml.ml_setfield(K, 'stages', 1)
            K = ml.ml_setfield(K, 'steps', 6)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'etdrk2'), 1)):
            K = ml.ml_setfield(K, 'order', 2)
            K = ml.ml_setfield(K, 'stages', 2)
            K = ml.ml_setfield(K, 'steps', 1)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'etdrk4'), 1)):
            K = ml.ml_setfield(K, 'order', 4)
            K = ml.ml_setfield(K, 'stages', 4)
            K = ml.ml_setfield(K, 'steps', 1)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'exprk5s8'), 1)):
            K = ml.ml_setfield(K, 'order', 5)
            K = ml.ml_setfield(K, 'stages', 8)
            K = ml.ml_setfield(K, 'steps', 1)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'friedli'), 1)):
            K = ml.ml_setfield(K, 'order', 4)
            K = ml.ml_setfield(K, 'stages', 4)
            K = ml.ml_setfield(K, 'steps', 1)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'hochbruck-ostermann'), 1)):
            K = ml.ml_setfield(K, 'order', 4)
            K = ml.ml_setfield(K, 'stages', 5)
            K = ml.ml_setfield(K, 'steps', 1)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'krogstad'), 1)):
            K = ml.ml_setfield(K, 'order', 4)
            K = ml.ml_setfield(K, 'stages', 4)
            K = ml.ml_setfield(K, 'steps', 1)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'minchev'), 1)):
            K = ml.ml_setfield(K, 'order', 4)
            K = ml.ml_setfield(K, 'stages', 4)
            K = ml.ml_setfield(K, 'steps', 1)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'strehmel-weiner'), 1)):
            K = ml.ml_setfield(K, 'order', 4)
            K = ml.ml_setfield(K, 'stages', 4)
            K = ml.ml_setfield(K, 'steps', 1)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'ablawson4'), 1)):
            K = ml.ml_setfield(K, 'order', 4)
            K = ml.ml_setfield(K, 'stages', 1)
            K = ml.ml_setfield(K, 'steps', 4)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'lawson4'), 1)):
            K = ml.ml_setfield(K, 'order', 4)
            K = ml.ml_setfield(K, 'stages', 4)
            K = ml.ml_setfield(K, 'steps', 1)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'genlawson41'), 1)):
            K = ml.ml_setfield(K, 'order', 4)
            K = ml.ml_setfield(K, 'stages', 4)
            K = ml.ml_setfield(K, 'steps', 1)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'genlawson42'), 1)):
            K = ml.ml_setfield(K, 'order', 4)
            K = ml.ml_setfield(K, 'stages', 4)
            K = ml.ml_setfield(K, 'steps', 2)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'genlawson43'), 1)):
            K = ml.ml_setfield(K, 'order', 4)
            K = ml.ml_setfield(K, 'stages', 4)
            K = ml.ml_setfield(K, 'steps', 3)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'genlawson44'), 1)):
            K = ml.ml_setfield(K, 'order', 5)
            K = ml.ml_setfield(K, 'stages', 4)
            K = ml.ml_setfield(K, 'steps', 4)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'genlawson45'), 1)):
            K = ml.ml_setfield(K, 'order', 6)
            K = ml.ml_setfield(K, 'stages', 4)
            K = ml.ml_setfield(K, 'steps', 5)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'modgenlawson41'), 1)):
            K = ml.ml_setfield(K, 'order', 4)
            K = ml.ml_setfield(K, 'stages', 4)
            K = ml.ml_setfield(K, 'steps', 1)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'modgenlawson42'), 1)):
            K = ml.ml_setfield(K, 'order', 4)
            K = ml.ml_setfield(K, 'stages', 4)
            K = ml.ml_setfield(K, 'steps', 2)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'modgenlawson43'), 1)):
            K = ml.ml_setfield(K, 'order', 4)
            K = ml.ml_setfield(K, 'stages', 4)
            K = ml.ml_setfield(K, 'steps', 3)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'modgenlawson44'), 1)):
            K = ml.ml_setfield(K, 'order', 5)
            K = ml.ml_setfield(K, 'stages', 4)
            K = ml.ml_setfield(K, 'steps', 4)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'modgenlawson45'), 1)):
            K = ml.ml_setfield(K, 'order', 6)
            K = ml.ml_setfield(K, 'stages', 4)
            K = ml.ml_setfield(K, 'steps', 5)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'pec423'), 1)):
            K = ml.ml_setfield(K, 'order', 4)
            K = ml.ml_setfield(K, 'stages', 2)
            K = ml.ml_setfield(K, 'steps', 3)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'pecec433'), 1)):
            K = ml.ml_setfield(K, 'order', 4)
            K = ml.ml_setfield(K, 'stages', 3)
            K = ml.ml_setfield(K, 'steps', 3)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'pec524'), 1)):
            K = ml.ml_setfield(K, 'order', 5)
            K = ml.ml_setfield(K, 'stages', 2)
            K = ml.ml_setfield(K, 'steps', 4)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'pecec534'), 1)):
            K = ml.ml_setfield(K, 'order', 5)
            K = ml.ml_setfield(K, 'stages', 3)
            K = ml.ml_setfield(K, 'steps', 4)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'pec625'), 1)):
            K = ml.ml_setfield(K, 'order', 6)
            K = ml.ml_setfield(K, 'stages', 2)
            K = ml.ml_setfield(K, 'steps', 5)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'pecec635'), 1)):
            K = ml.ml_setfield(K, 'order', 6)
            K = ml.ml_setfield(K, 'stages', 3)
            K = ml.ml_setfield(K, 'steps', 5)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'pec726'), 1)):
            K = ml.ml_setfield(K, 'order', 7)
            K = ml.ml_setfield(K, 'stages', 2)
            K = ml.ml_setfield(K, 'steps', 6)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'pecec736'), 1)):
            K = ml.ml_setfield(K, 'order', 7)
            K = ml.ml_setfield(K, 'stages', 3)
            K = ml.ml_setfield(K, 'steps', 6)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        else:
            ml.error('EXPINTEG:constructor', 'Unrecognized scheme.')
        return K

# --- Bound standalone @ClassName/*.m methods ---
from . import computeCoeffs as _m_computeCoeffs
expinteg.computeCoeffs = _m_computeCoeffs.computeCoeffs
from . import gammaEval as _m_gammaEval
expinteg.gammaEval = staticmethod(_m_gammaEval.gammaEval)
from . import gammaFun as _m_gammaFun
expinteg.gammaFun = staticmethod(_m_gammaFun.gammaFun)
from . import oneStep as _m_oneStep
expinteg.oneStep = _m_oneStep.oneStep
from . import phiEval as _m_phiEval
expinteg.phiEval = staticmethod(_m_phiEval.phiEval)
from . import phiFun as _m_phiFun
expinteg.phiFun = staticmethod(_m_phiFun.phiFun)
from . import psiEval as _m_psiEval
expinteg.psiEval = staticmethod(_m_psiEval.psiEval)
from . import startMultistep as _m_startMultistep
expinteg.startMultistep = _m_startMultistep.startMultistep
