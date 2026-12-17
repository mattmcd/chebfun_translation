"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@linBlock/linBlock.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
blockCoeff = LazySymbol('chebfun_target.translated.blockCoeff._class', 'blockCoeff')
blockFunction = LazySymbol('chebfun_target.translated.blockFunction._class', 'blockFunction')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class linBlock(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.domain = ml.ml_empty()
        obj.stack = ml.ml_empty()
        obj.diffOrder = 0
        obj.iszero = ml.false
        obj.isNotDiffOrInt = ml.false

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'linBlock'):
            return getattr(_arg0_cls, 'linBlock')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(A: Any, *_varargin: Any) -> Any:
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            p = cheboppref()
            A = ml.ml_setfield(A, 'domain', ml.ml_getfield(p, 'domain'))
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 1)) and ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 1), 'linBlock')))):
            A = ml.ml_cell_get(varargin, 1)
            return A
        else:
            A = ml.ml_setfield(A, 'domain', ml.ml_cell_get(varargin, 1))
        return A

    def toFunction(A: Any) -> Any:
        f = ml.ml_empty()
        B = blockFunction(A)
        f = ml.ml_getfield(B, 'func')
        return f

    def toCoeff(A: Any, *_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        c = ml.ml_empty()
        B = blockCoeff(A, *(varargin[0] if varargin else ()))
        c = chebmatrix(ml.ml_getfield(B, 'coeffs'))
        return c

    def minus(A: Any, B: Any = _UNSET) -> Any:
        C = ml.ml_empty()
        C = ml.ml_add(A, ml.ml_neg(B))
        return C

    def horzcat(*_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        C = ml.ml_empty()
        kill = ml.cellfun(ml.isempty, varargin)
        C = chebmatrix(ml.ml_get(varargin, ml.ml_not(kill)))
        return C

    def spy(A: Any, *_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        ml.ml_dispatch('spy', chebmatrix(ml.ml_cell((A,))), *(varargin[0] if varargin else ()))
        return None

    def vertcat(*_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        C = ml.ml_empty()
        kill = ml.cellfun(ml.isempty, varargin)
        C = chebmatrix(ml.ml_ctranspose(ml.ml_get(varargin, ml.ml_not(kill))))
        return C

# --- Bound standalone @ClassName/*.m methods ---

# --- Auto-wired Python operator dunders ---
def _dunder_sub(self: Any, other: Any) -> Any:
    return linBlock.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return linBlock.minus(other, self)
linBlock.__sub__ = _dunder_sub
linBlock.__rsub__ = _dunder_rsub
