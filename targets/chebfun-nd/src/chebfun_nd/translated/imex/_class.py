"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@imex/imex.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated.spinscheme._class import spinscheme as spinscheme

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class imex(spinscheme):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'imex'):
            return getattr(_arg0_cls, 'imex')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(K: Any, schemeName: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (schemeName,) if _a is not _UNSET])
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            return K
        if ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'imexbdf4'), 1)):
            K = ml.ml_setfield(K, 'order', 4)
            K = ml.ml_setfield(K, 'stages', 1)
            K = ml.ml_setfield(K, 'steps', 4)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(schemeName, 'lirk4'), 1)):
            K = ml.ml_setfield(K, 'order', 4)
            K = ml.ml_setfield(K, 'stages', 5)
            K = ml.ml_setfield(K, 'steps', 1)
            K = ml.ml_setfield(K, 'scheme', schemeName)
        else:
            ml.error('IMEX:constructor', 'Unrecognized scheme.')
        return K

# --- Bound standalone @ClassName/*.m methods ---
from . import computeCoeffs as _m_computeCoeffs
imex.computeCoeffs = _m_computeCoeffs.computeCoeffs
from . import oneStep as _m_oneStep
imex.oneStep = _m_oneStep.oneStep
from . import startMultistep as _m_startMultistep
imex.startMultistep = _m_startMultistep.startMultistep
