"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@blockCoeff/blockCoeff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class blockCoeff(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.coeffs = ml.ml_empty()
        obj.domain = ml.ml_empty()
        obj.pref = chebfunpref()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'blockCoeff'):
            return getattr(_arg0_cls, 'blockCoeff')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(A: Any, *_varargin: Any) -> Any:
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        dummy = ml.ml_empty()
        if ml.ml_bool(ml.isempty(ml.ml_cell_get(varargin, 1))):
            pref = cheboppref()
            A = ml.ml_setfield(A, 'domain', ml.ml_getfield(pref, 'domain'))
            return A
        elif ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 1), 'linBlock')):
            L = ml.ml_cell_get(varargin, 1)
            dummy = blockCoeff(ml.ml_empty())
            dummy = ml.ml_setfield(dummy, 'domain', ml.ml_getfield(L, 'domain'))
            if ml.ml_bool(ml.ml_eq(_nargin, 2)):
                dummy = ml.ml_setfield(dummy, 'pref', ml.ml_cell_get(varargin, 2))
            A = ml.ml_get(ml.ml_getfield(L, 'stack', False), dummy)
        else:
            f = ml.ml_cell_get(varargin, 1)
            if ml.ml_bool(ml.ml_not(ml.iscell(f))):
                f = ml.ml_cell((f,))
            A = ml.ml_setfield(A, 'coeffs', f)
            A = ml.ml_setfield(A, 'domain', ml.ml_cell_get(varargin, 2))
            if ml.ml_bool(ml.ml_eq(_nargin, 3)):
                A = ml.ml_setfield(A, 'pref', ml.ml_cell_get(varargin, 3))
        return A

    def eye(A: Any) -> Any:
        I = ml.ml_empty()
        I = blockCoeff(chebfun(1, ml.ml_getfield(A, 'domain'), ml.ml_getfield(A, 'pref')), ml.ml_getfield(A, 'domain'))
        return I

    def zeros(A: Any) -> Any:
        I = ml.ml_empty()
        I = blockCoeff(chebfun(0, ml.ml_getfield(A, 'domain'), ml.ml_getfield(A, 'pref')), ml.ml_getfield(A, 'domain'))
        return I

    def mult(A: Any, f: Any = _UNSET) -> Any:
        F = ml.ml_empty()
        F = blockCoeff(f, ml.ml_getfield(A, 'domain'))
        return F

    def cumsum(A: Any, m: Any = _UNSET) -> Any:
        C = ml.ml_empty()
        ml.error('CHEBFUN:BLOCKCOEFF:cumsum:notSupported', 'Conversion of integration to coefficients is not supported.')
        return C

    def diff(A: Any, order: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (A, order) if _a is not _UNSET])
        D = ml.ml_empty()
        c = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            order = 1
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(A, 'coeffs')))):
            D = A
        else:
            D = ml.eye(A)
        c = ml.ml_getfield(D, 'coeffs')
        for d in ml.ml_iter(ml.ml_colon(1, order)):
            m = ml.numel(c)
            c = ml.ml_get(c, ml.ml_horzcat(1, ml.ml_colon(1, m)))
            for k in ml.ml_iter(ml.ml_colon(2, m)):
                c = ml.ml_cell_set(c, ml.ml_add(ml.diff(ml.ml_cell_get(c, k)), ml.ml_cell_get(c, ml.ml_add(k, 1))), k)
            c = ml.ml_cell_set(c, ml.diff(ml.ml_cell_get(c, ml.ml_add(m, 1))), ml.ml_add(m, 1))
        D = blockCoeff(c, ml.ml_getfield(A, 'domain'))
        return D

    def sum(A: Any) -> Any:
        S = ml.ml_empty()
        ml.error('CHEBFUN:BLOCKCOEFF:sum:notSupported', 'Conversion of integration to coefficients is not supported.')
        return S

    def feval(A: Any, location: Any = _UNSET, direction: Any = _UNSET) -> Any:
        E = ml.ml_empty()
        ml.error('CHEBFUN:BLOCKCOEFF:feval:notSupported', 'Conversion of evaluation to coefficients is not supported.')
        return E

    def inner(f: Any) -> Any:
        F = ml.ml_empty()
        ml.error('CHEBFUN:BLOCKCOEFF:inner:notSupported', 'Conversion of inner product to coefficients is not supported.')
        return F

    def mtimes(A: Any, B: Any = _UNSET) -> Any:
        C = ml.ml_empty()
        c = ml.ml_empty()
        if ml.ml_bool(ml.isnumeric(A)):
            c = ml.ml_getfield(B, 'coeffs')
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(B, 'coeffs')))):
                c = ml.ml_cell_set(c, ml.ml_mtimes(A, ml.ml_cell_get(c, k)), k)
            C = blockCoeff(c, ml.ml_getfield(B, 'domain'))
            return C
        elif ml.ml_bool(ml.isnumeric(B)):
            C = ml.ml_mtimes(B, A)
            return C
        if ml.ml_bool((ml.ml_bool(ml.isempty(ml.ml_getfield(A, 'coeffs'))) or ml.ml_bool(ml.isempty(ml.ml_getfield(B, 'coeffs'))))):
            C = blockCoeff(ml.ml_empty())
            return C
        c = ml.ml_getfield(B, 'coeffs')
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(B, 'coeffs')))):
            c = ml.ml_cell_set(c, ml.ml_times(ml.ml_cell_get(ml.ml_getfield(A, 'coeffs', False), ml.ml_end(ml.ml_getfield(A, 'coeffs', False), 0, 1)), ml.ml_cell_get(c, k)), k)
        if ml.ml_bool(ml.ml_gt(ml.numel(ml.ml_getfield(A, 'coeffs')), 1)):
            z = ml.ml_cell((ml.ml_mtimes(0, ml.ml_cell_get(c, 1)),))
        for j in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(ml.numel(ml.ml_getfield(A, 'coeffs')), 1))):
            B = ml.diff(B)
            c = ml.ml_horzcat(z, c)
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(B, 'coeffs')))):
                c = ml.ml_cell_set(c, ml.ml_add(ml.ml_cell_get(c, k), ml.ml_times(ml.ml_cell_get(ml.ml_getfield(A, 'coeffs', False), ml.ml_sub(ml.ml_end(ml.ml_getfield(A, 'coeffs', False), 0, 1), j)), ml.ml_cell_get(ml.ml_getfield(B, 'coeffs', False), k))), k)
        C = blockCoeff(c, ml.ml_getfield(A, 'domain'))
        return C

    def plus(A: Any, B: Any = _UNSET) -> Any:
        if A is not _UNSET:
            A = ml.ml_copy(A)
        if B is not _UNSET:
            B = ml.ml_copy(B)
        C = ml.ml_empty()
        c = ml.ml_empty()
        sA = ml.numel(ml.ml_getfield(A, 'coeffs'))
        sB = ml.numel(ml.ml_getfield(B, 'coeffs'))
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(sA, 0)) or ml.ml_bool(ml.ml_eq(sB, 0)))):
            C = blockCoeff(ml.ml_empty())
            return C
        if ml.ml_bool(ml.ml_lt(sA, sB)):
            z = ml.ml_cell((ml.ml_mtimes(0, ml.ml_cell_get(ml.ml_getfield(A, 'coeffs', False), 1)),))
            A = ml.ml_setfield(A, 'coeffs', ml.ml_horzcat(ml.repmat(z, 1, ml.ml_sub(sB, sA)), ml.ml_getfield(A, 'coeffs')))
            sA = sB
        elif ml.ml_bool(ml.ml_lt(sB, sA)):
            z = ml.ml_cell((ml.ml_mtimes(0, ml.ml_cell_get(ml.ml_getfield(B, 'coeffs', False), 1)),))
            B = ml.ml_setfield(B, 'coeffs', ml.ml_horzcat(ml.repmat(z, 1, ml.ml_sub(sA, sB)), ml.ml_getfield(B, 'coeffs')))
        c = ml.cell(1, sA)
        for k in ml.ml_iter(ml.ml_colon(1, sA)):
            c = ml.ml_cell_set(c, ml.ml_add(ml.ml_cell_get(ml.ml_getfield(A, 'coeffs', False), k), ml.ml_cell_get(ml.ml_getfield(B, 'coeffs', False), k)), k)
        C = blockCoeff(c, ml.ml_getfield(A, 'domain'))
        return C

    def uminus(A: Any) -> Any:
        if A is not _UNSET:
            A = ml.ml_copy(A)
        A = ml.ml_setfield(A, 'coeffs', ml.cellfun(ml.ml_neg, ml.ml_getfield(A, 'coeffs'), 'uniform', ml.false))
        return A

    def uplus(A: Any) -> Any:
        return A

# --- Bound standalone @ClassName/*.m methods ---

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return blockCoeff.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return blockCoeff.plus(other, self)
blockCoeff.__add__ = _dunder_add
blockCoeff.__radd__ = _dunder_radd
blockCoeff.__neg__ = lambda self: blockCoeff.uminus(self)
blockCoeff.__pos__ = lambda self: blockCoeff.uplus(self)
blockCoeff.__mul__ = lambda self, other: blockCoeff.mtimes(self, other)
blockCoeff.__rmul__ = lambda self, other: blockCoeff.mtimes(other, self)
blockCoeff.__matmul__ = lambda self, other: blockCoeff.mtimes(self, other)
blockCoeff.__call__ = lambda self, *args: blockCoeff.feval(self, *args)
