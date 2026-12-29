"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinpref2/spinpref2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated.spinpreference._class import spinpreference as spinpreference

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class spinpref2(spinpreference):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.Clim = ml.ml_empty()
        obj.colormap = ml.ml_empty()
        obj.M = ml.ml_empty()
        obj.view = ml.ml_horzcat(0, 90)

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'spinpref2'):
            return getattr(_arg0_cls, 'spinpref2')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(pref: Any, *_varargin: Any) -> Any:
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = ml.ml_setfield(pref, 'colormap', 'parula')
            pref = ml.ml_setfield(pref, 'dataplot', 'real')
            pref = ml.ml_setfield(pref, 'dealias', 'off')
            pref = ml.ml_setfield(pref, 'iterplot', 1)
            pref = ml.ml_setfield(pref, 'M', 32)
            pref = ml.ml_setfield(pref, 'Nplot', 128)
            pref = ml.ml_setfield(pref, 'plot', 'movie')
            pref = ml.ml_setfield(pref, 'scheme', 'etdrk4')
        else:
            pref = spinpref2()
            for k in ml.ml_iter(ml.ml_colon(1, ml.ml_mrdivide(_nargin, 2))):
                setattr(pref, str(ml.ml_cell_get(varargin, ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 1))), ml.ml_cell_get(varargin, ml.ml_mtimes(2, k)))
        return pref

# --- Bound standalone @ClassName/*.m methods ---
