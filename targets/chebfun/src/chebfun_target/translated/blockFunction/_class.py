"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@blockFunction/blockFunction.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class blockFunction(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.func = ml.ml_empty()
        obj.domain = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'blockFunction'):
            return getattr(_arg0_cls, 'blockFunction')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(A: Any, *_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        dummy = ml.ml_empty()
        if ml.ml_bool(ml.isempty(ml.ml_cell_get(varargin, 1))):
            pref = cheboppref()
            A = ml.ml_setfield(A, 'domain', ml.ml_getfield(pref, 'domain'))
            return A
        elif ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 1), 'linBlock')):
            L = ml.ml_cell_get(varargin, 1)
            dummy = blockFunction(ml.ml_empty())
            dummy = ml.ml_setfield(dummy, 'domain', ml.ml_getfield(L, 'domain'))
            A = ml.ml_get(ml.ml_getfield(L, 'stack', False), dummy)
        else:
            A = ml.ml_setfield(A, 'func', ml.ml_cell_get(varargin, 1))
        return A

    def compose(A: Any, g: Any = _UNSET) -> Any:
        E = ml.ml_empty()
        E = blockFunction((lambda g=g: (lambda u: ml.compose(g, u)))())
        return E

    def cumsum(A: Any, m: Any = _UNSET) -> Any:
        C = ml.ml_empty()
        C = blockFunction((lambda m=m: (lambda u: ml.cumsum(u, m)))())
        return C

    def diff(A: Any, m: Any = _UNSET) -> Any:
        D = ml.ml_empty()
        D = blockFunction((lambda m=m: (lambda z: ml.diff(z, m)))())
        return D

    def eye(A: Any) -> Any:
        I = ml.ml_empty()
        I = blockFunction((lambda z: z))
        return I

    def feval(A: Any, location: Any = _UNSET, direction: Any = _UNSET) -> Any:
        E = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(direction, 0)):
            E = blockFunction((lambda location=location: (lambda u: ml.feval(u, location, 'left')))())
        elif ml.ml_bool(ml.ml_gt(direction, 0)):
            E = blockFunction((lambda location=location: (lambda u: ml.feval(u, location, 'right')))())
        else:
            E = blockFunction((lambda location=location: (lambda u: ml.feval(u, location)))())
        return E

    def inner(A: Any, f: Any = _UNSET) -> Any:
        F = ml.ml_empty()
        F = blockFunction((lambda f=f: (lambda z: ml.ml_mtimes(ml.ml_ctranspose(f), z)))())
        return F

    def mtimes(A: Any, B: Any = _UNSET) -> Any:
        C = ml.ml_empty()
        if ml.ml_bool(ml.isnumeric(A)):
            C = blockFunction((lambda A=A, B=B: (lambda z: ml.ml_mtimes(A, ml.ml_get(ml.ml_getfield(B, 'func', False), z))))())
        else:
            C = blockFunction((lambda A=A, B=B: (lambda z: ml.ml_get(ml.ml_getfield(A, 'func', False), ml.ml_get(ml.ml_getfield(B, 'func', False), z))))())
        return C

    def mult(A: Any, f: Any = _UNSET) -> Any:
        F = ml.ml_empty()
        def mytimes(f: Any = _UNSET, z: Any = _UNSET) -> Any:
            if z is not _UNSET:
                z = ml.ml_copy(z)
            out = ml.ml_empty()
            if ml.ml_bool(ml.ml_eq(ml.size(f, 2), 1)):
                for k in ml.ml_iter(ml.ml_colon(1, ml.size(z, 2))):
                    z = ml.ml_set_cow(z, ml.ml_times(f, ml.ml_get(z, ml.ML_COLON, k)), ml.ML_COLON, k)
                out = z
            else:
                out = ml.ml_times(f, z)
            return out

        F = blockFunction((lambda f=f: (lambda z: mytimes(f, z)))())
        return F

    def plus(A: Any, B: Any = _UNSET) -> Any:
        C = ml.ml_empty()
        C = blockFunction((lambda A=A, B=B: (lambda z: ml.ml_add(ml.ml_get(ml.ml_getfield(A, 'func', False), z), ml.ml_get(ml.ml_getfield(B, 'func', False), z))))())
        return C

    def outer(A: Any, f: Any = _UNSET, g: Any = _UNSET) -> Any:
        F = ml.ml_empty()
        F = blockFunction((lambda f=f, g=g: (lambda z: ml.ml_mtimes(f, ml.ml_mtimes(g, z))))())
        return F

    def sum(A: Any) -> Any:
        S = ml.ml_empty()
        S = blockFunction((lambda z: ml.sum(z)))
        return S

    def uminus(A: Any) -> Any:
        C = ml.ml_empty()
        C = blockFunction((lambda A=A: (lambda z: ml.ml_neg(ml.ml_get(ml.ml_getfield(A, 'func', False), z))))())
        return C

    def uplus(A: Any) -> Any:
        return A

    def zero(A: Any) -> Any:
        z = ml.ml_empty()
        z = blockFunction((lambda u: 0))
        return z

    def zeros(A: Any) -> Any:
        Z = ml.ml_empty()
        Z = blockFunction((lambda A=A: (lambda z: chebfun(0, ml.ml_getfield(A, 'domain'))))())
        return Z

# --- Bound standalone @ClassName/*.m methods ---
from . import fred as _m_fred
blockFunction.fred = _m_fred.fred
from . import volt as _m_volt
blockFunction.volt = _m_volt.volt

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return blockFunction.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return blockFunction.plus(other, self)
blockFunction.__add__ = _dunder_add
blockFunction.__radd__ = _dunder_radd
blockFunction.__neg__ = lambda self: blockFunction.uminus(self)
blockFunction.__pos__ = lambda self: blockFunction.uplus(self)
blockFunction.__mul__ = lambda self, other: blockFunction.mtimes(self, other)
blockFunction.__rmul__ = lambda self, other: blockFunction.mtimes(other, self)
blockFunction.__matmul__ = lambda self, other: blockFunction.mtimes(self, other)
blockFunction.__call__ = lambda self, *args: blockFunction.feval(self, *args)
