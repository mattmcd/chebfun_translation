"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@mapping/mapping.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class mapping(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.For = ml.ml_empty()
        obj.Der = ml.ml_empty()
        obj.Inv = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'mapping'):
            return getattr(_arg0_cls, 'mapping')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(obj: Any, For: Any = _UNSET, Der: Any = _UNSET, Inv: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (For, Der, Inv) if _a is not _UNSET])
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            return obj
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 1)) and ml.ml_bool(ml.isa(For, 'mapping')))):
            obj = For
            return obj
        obj = ml.ml_setfield(obj, 'For', For)
        obj = ml.ml_setfield(obj, 'Der', Der)
        obj = ml.ml_setfield(obj, 'Inv', Inv)
        return obj

    def feval(map: Any, x: Any = _UNSET) -> Any:
        out = ml.ml_empty()
        out = ml.feval(ml.ml_getfield(map, 'For'), x)
        return out

    def inv(map: Any) -> Any:
        out = ml.ml_empty()
        out = ml.ml_setfield(out, 'For', ml.ml_getfield(map, 'Inv'))
        out = ml.ml_setfield(out, 'Der', (lambda map=map: (lambda x: ml.ml_rdivide(1, ml.ml_get(ml.ml_getfield(map, 'Der', False), x))))())
        out = ml.ml_setfield(out, 'Inv', ml.ml_getfield(map, 'For'))
        return out

    @staticmethod
    def linear(ends: Any = _UNSET) -> Any:
        map = ml.ml_empty()
        a = ml.ml_get(ends, 1)
        b = ml.ml_get(ends, 2)
        ForHandle = (lambda a=a, b=b: (lambda y: ml.ml_add(ml.ml_mrdivide(ml.ml_mtimes(b, ml.ml_add(y, 1)), 2), ml.ml_mrdivide(ml.ml_mtimes(a, ml.ml_sub(1, y)), 2))))()
        DerHandle = (lambda a=a, b=b: (lambda y: ml.ml_add(ml.ml_mrdivide(ml.ml_sub(b, a), 2), ml.ml_mtimes(0, y))))()
        InvHandle = (lambda a=a, b=b: (lambda x: ml.ml_sub(ml.ml_mrdivide(ml.ml_sub(x, a), ml.ml_sub(b, a)), ml.ml_mrdivide(ml.ml_sub(b, x), ml.ml_sub(b, a)))))()
        map = mapping(ForHandle, DerHandle, InvHandle)
        return map

    @staticmethod
    def unbounded(ends: Any = _UNSET) -> Any:
        map = ml.ml_empty()
        a = ml.ml_get(ends, 1)
        b = ml.ml_get(ends, 2)
        s = 1
        c = 0
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(a, ml.ml_neg(ml.inf))) and ml.ml_bool(ml.ml_eq(b, ml.inf)))):
            ForHandle = (lambda c=c, s=s: (lambda y: ml.ml_add(ml.ml_rdivide(ml.ml_mtimes(ml.ml_mtimes(5, s), y), ml.ml_sub(1, ml.min(ml.ml_power(y, 2), 1))), c)))()
            InvHandle = (lambda s=s: (lambda x: ml.ml_rdivide(ml.ml_mtimes(2, x), ml.ml_add(ml.ml_mtimes(5, s), ml.sqrt(ml.ml_add(ml.ml_mtimes(25, ml.ml_mpower(s, 2)), ml.ml_mtimes(4, ml.ml_power(x, 2))))))))()
            DerHandle = (lambda s=s: (lambda y: ml.ml_rdivide(ml.ml_mtimes(ml.ml_mtimes(5, s), ml.ml_add(1, ml.ml_power(y, 2))), ml.ml_power(ml.ml_sub(1, ml.ml_power(y, 2)), 2))))()
        elif ml.ml_bool(ml.ml_eq(a, ml.ml_neg(ml.inf))):
            ForHandle = (lambda b=b, s=s: (lambda y: ml.ml_add(ml.ml_rdivide(ml.ml_mtimes(ml.ml_mtimes(15, s), ml.ml_sub(y, 1)), ml.ml_add(y, 1)), b)))()
            InvHandle = (lambda b=b, s=s: (lambda x: ml.ml_rdivide(ml.ml_sub(ml.ml_add(ml.ml_mtimes(15, s), x), b), ml.ml_add(ml.ml_sub(ml.ml_mtimes(15, s), x), b))))()
            DerHandle = (lambda s=s: (lambda y: ml.ml_rdivide(ml.ml_mtimes(ml.ml_mtimes(15, s), 2), ml.ml_power(ml.ml_add(y, 1), 2))))()
        elif ml.ml_bool(ml.ml_eq(b, ml.inf)):
            ForHandle = (lambda a=a, s=s: (lambda y: ml.ml_add(ml.ml_rdivide(ml.ml_mtimes(ml.ml_mtimes(15, s), ml.ml_add(y, 1)), ml.ml_sub(1, y)), a)))()
            InvHandle = (lambda a=a, s=s: (lambda x: ml.ml_rdivide(ml.ml_sub(ml.ml_add(ml.ml_mtimes(ml.ml_neg(15), s), x), a), ml.ml_sub(ml.ml_add(ml.ml_mtimes(15, s), x), a))))()
            DerHandle = (lambda s=s: (lambda y: ml.ml_rdivide(ml.ml_mtimes(ml.ml_mtimes(15, s), 2), ml.ml_power(ml.ml_sub(y, 1), 2))))()
        else:
            ml.error('CHEBFUN:UNBNDFUN:createMap:input', 'Error: Check input.')
        map = mapping(ForHandle, DerHandle, InvHandle)
        return map

# --- Bound standalone @ClassName/*.m methods ---

# --- Auto-wired Python operator dunders ---
mapping.__call__ = lambda self, *args: mapping.feval(self, *args)
