"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@linopConstraint/linopConstraint.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class linopConstraint(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.functional = ml.ml_empty()
        obj.values = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'linopConstraint'):
            return getattr(_arg0_cls, 'linopConstraint')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(C: Any, op: Any = _UNSET, vals: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (op, vals) if _a is not _UNSET])
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            return C
        C = ml.ml_setfield(C, 'functional', op)
        C = ml.ml_setfield(C, 'values', vals)
        return C

    def length(C: Any) -> Any:
        n = ml.ml_empty()
        n = ml.size(ml.ml_getfield(C, 'functional'), 1)
        return n

    def isempty(C: Any) -> Any:
        e = ml.ml_empty()
        e = ml.isempty(ml.ml_getfield(C, 'functional'))
        return e

    def append(C: Any, func: Any = _UNSET, value: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (C, func, value) if _a is not _UNSET])
        if C is not _UNSET:
            C = ml.ml_copy(C)
        if ml.ml_bool(ml.isempty(func)):
            return C
        ml.validateattributes(func, ml.ml_cell(('linBlock', 'chebmatrix')), ml.ml_cell())
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            value = 0
        ml.validateattributes(value, ml.ml_cell(('double',)), ml.ml_cell())
        C = ml.ml_setfield(C, 'functional', ml.ml_vertcat(ml.ml_getfield(C, 'functional'), func))
        C = ml.ml_setfield(C, 'values', ml.ml_vertcat(ml.ml_getfield(C, 'values'), value))
        return C

    def uminus(C: Any) -> Any:
        if C is not _UNSET:
            C = ml.ml_copy(C)
        C = ml.ml_setfield(C, 'values', ml.ml_neg(ml.ml_getfield(C, 'values')))
        return C

# --- Bound standalone @ClassName/*.m methods ---

# --- Auto-wired Python operator dunders ---
linopConstraint.__neg__ = lambda self: linopConstraint.uminus(self)
linopConstraint.__len__ = lambda self: int(ml.ml_scalar(linopConstraint.length(self)))
