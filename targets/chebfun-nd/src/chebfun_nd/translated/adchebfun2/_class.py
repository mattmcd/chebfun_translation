"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@adchebfun2/adchebfun2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class adchebfun2(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.func = ml.ml_empty()
        obj.jacobian = ml.ml_empty()
        obj.domain = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'adchebfun2'):
            return getattr(_arg0_cls, 'adchebfun2')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(V: Any, *_varargin: Any) -> Any:
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            return V
        elif ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 1), 'chebfun2')):
            V = ml.ml_setfield(V, 'func', ml.ml_cell_get(varargin, ml.ML_COLON))
            V = ml.ml_setfield(V, 'jacobian', ml.ml_cell((1,)))
        else:
            tempFunc = chebfun2(*(varargin[0] if varargin else ()))
            V = adchebfun2(tempFunc)
        return V

    def cos(fin: Any) -> Any:
        if fin is not _UNSET:
            fin = ml.ml_copy(fin)
        fout = ml.ml_empty()
        fout = fin
        fout = ml.ml_setfield(fout, 'func', ml.cos(ml.ml_getfield(fin, 'func')))
        fout = ml.ml_setfield(fout, 'jacobian', ml.ml_mtimes(ml.ml_neg(ml.sin(ml.ml_getfield(fin, 'func'))), ml.ml_getfield(fin, 'jacobian')))
        return fout

    def diff(f: Any, *_varargin: Any) -> Any:
        _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if f is not _UNSET:
            f = ml.ml_copy(f)
        newCell = ml.ml_empty()
        f = ml.ml_setfield(f, 'func', ml.diff(ml.ml_getfield(f, 'func'), *(varargin[0] if varargin else ())))
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            nx = 0
            ny = 1
        elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
            order = ml.ml_cell_get(varargin, 1)
            if ml.ml_bool(ml.ml_eq(ml.length(order), 1)):
                nx = 0
                ny = order
            elif ml.ml_bool(ml.ml_eq(ml.length(order), 2)):
                nx = ml.ml_get(order, 1)
                ny = ml.ml_get(order, 2)
            else:
                ml.error('CHEBFUN2:DIFF', 'Undetermined direction of differentiation.')
        else:
            order = ml.ml_cell_get(varargin, 1)
            dim = ml.ml_cell_get(varargin, 2)
            if ml.ml_bool(ml.ml_eq(dim, 1)):
                nx = 0
                ny = order
            else:
                nx = order
                ny = 0
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, ml.ml_getfield(f, 'jacobian'))
        mA = _out_0
        nA = _out_1
        newCell = ml.num2cell(ml.zeros(ml.ml_add(mA, ny), ml.ml_add(nA, nx)))
        newCell = ml.ml_set_cow(newCell, ml.ml_getfield(f, 'jacobian'), ml.ml_colon(ml.ml_add(ml.ml_sub(ml.ml_end(newCell, 0, 2), mA), 1), ml.ml_end(newCell, 0, 2)), ml.ml_colon(ml.ml_add(ml.ml_sub(ml.ml_end(newCell, 1, 2), nA), 1), ml.ml_end(newCell, 1, 2)))
        f = ml.ml_setfield(f, 'jacobian', newCell)
        return f

    def diffx(f: Any, k: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (f, k) if _a is not _UNSET])
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            k = 1
        f = ml.diff(f, k, 2)
        return f

    def diffy(f: Any, k: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (f, k) if _a is not _UNSET])
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            k = 1
        f = ml.diff(f, k, 1)
        return f

    def divergence(F: Any) -> Any:
        f = ml.ml_empty()
        f = ml.ml_add(ml.diff(ml.ml_get(F, 1), 1, 2), ml.diff(ml.ml_get(F, 2), 1, 1))
        return f

    def gradient(f: Any) -> Any:
        F = ml.ml_empty()
        fx = ml.diff(f, 1, 2)
        fy = ml.diff(f, 1, 1)
        F = ml.ml_horzcat(fx, fy)
        return F

    def isempty(f: Any) -> Any:
        out = ml.ml_empty()
        out = ml.isempty(ml.ml_getfield(f, 'func'))
        return out

    def lap(f: Any) -> Any:
        L = ml.ml_empty()
        L = ml.ml_dispatch('laplacian', f)
        return L

    def laplacian(f: Any) -> Any:
        L = ml.ml_empty()
        L = ml.ml_add(ml.diff(f, 2, 2), ml.diff(f, 2, 1))
        return L

    def minus(f: Any, g: Any = _UNSET) -> Any:
        f = ml.ml_add(f, ml.ml_neg(g))
        return f

    def mrdivide(f: Any, g: Any = _UNSET) -> Any:
        F = ml.ml_empty()
        F = f
        if ml.ml_bool(ml.isa(g, 'double')):
            F = ml.ml_mtimes(F, ml.ml_mrdivide(1, g))
        else:
            ml.error('ADCHEBFUN2:mrdivide:ADchebfun2', 'Did you mean ./ ?')
        return F

    def mtimes(f: Any, g: Any = _UNSET) -> Any:
        if g is not _UNSET:
            g = ml.ml_copy(g)
        h = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
            h = adchebfun2()
            return h
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(f, 'chebfun2')) and ml.ml_bool(ml.isa(g, 'adchebfun2')))) or ml.ml_bool((ml.ml_bool(ml.isa(f, 'adchebfun2')) and ml.ml_bool(ml.isa(g, 'chebfun2')))))):
            msg1 = 'Cannot use * between chebfun2 and adchebfun2.\\n'
            msg2 = 'Did you mean .* ?'
            msg = ml.strcat(msg1, msg2)
            ml.error('ADCHEBFUN2:mtimes:InvalidOperation', msg)
        if ml.ml_bool(ml.isa(f, 'double')):
            h = g
            h = ml.ml_setfield(h, 'func', ml.ml_mtimes(f, ml.ml_vertcat(ml.ml_getfield(g, 'func'))))
            h = ml.ml_setfield(h, 'jacobian', ml.cellfun(ml.ml_mtimes, ml.ml_getfield(g, 'jacobian'), ml.repmat(ml.ml_cell((f,)), ml.size(ml.ml_getfield(g, 'jacobian'))), 'UniformOutput', ml.false))
        elif ml.ml_bool(ml.isa(g, 'double')):
            h = ml.ml_mtimes(g, f)
        return h

    def plot(f: Any) -> Any:
        _nargout = ml.nargout()
        with ml.nargout_context(1):
            varargout = ml.ml_cell()
            if ml.ml_bool(ml.ml_gt(_nargout, 0)):
                varargout = ml.ml_cell((ml.ml_dispatch('plot', ml.ml_getfield(f, 'func')),))
            else:
                ml.ml_dispatch('plot', ml.ml_getfield(f, 'func'))
            return ml.ml_unpack_varargout(varargout, _nargout)

    def plus(f: Any, g: Any = _UNSET) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        h = ml.ml_empty()
        newA = ml.ml_empty()
        newB = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
            h = adchebfun2()
            return h
        if ml.ml_bool(ml.ml_not(ml.isa(f, 'adchebfun2'))):
            h = ml.ml_add(g, f)
            return h
        if ml.ml_bool(ml.isa(g, 'adchebfun2')):
            h = f
            h = ml.ml_setfield(h, 'func', ml.ml_add(ml.ml_getfield(f, 'func'), ml.ml_getfield(g, 'func')))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, ml.ml_getfield(f, 'jacobian'))
            mA = _out_0
            nA = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, ml.ml_getfield(g, 'jacobian'))
            mB = _out_0
            nB = _out_1
            newA = ml.num2cell(ml.zeros(ml.max(mA, mB), ml.max(nA, nB)))
            newB = newA
            newA = ml.ml_set_cow(newA, ml.ml_getfield(f, 'jacobian'), ml.ml_colon(1, mA), ml.ml_colon(1, nA))
            newB = ml.ml_set_cow(newB, ml.ml_getfield(g, 'jacobian'), ml.ml_colon(1, mB), ml.ml_colon(1, nB))
            h = f
            h = ml.ml_setfield(h, 'jacobian', ml.cellfun(ml.ml_add, newA, newB, 'UniformOutput', ml.false))
        elif ml.ml_bool((ml.ml_bool(ml.isa(g, 'chebfun2')) or ml.ml_bool(ml.isa(g, 'double')))):
            h = f
            h = ml.ml_setfield(h, 'func', ml.ml_add(ml.ml_getfield(f, 'func'), g))
        else:
            ml.error('ADCHEBFUN2:plus:type', 'Cannot add these two objects together.')
        return h

    def sin(fin: Any) -> Any:
        if fin is not _UNSET:
            fin = ml.ml_copy(fin)
        fout = ml.ml_empty()
        fout = fin
        fout = ml.ml_setfield(fout, 'func', ml.sin(ml.ml_getfield(fin, 'func')))
        fout = ml.ml_setfield(fout, 'jacobian', ml.ml_mtimes(ml.cos(ml.ml_getfield(fin, 'func')), ml.ml_getfield(fin, 'jacobian')))
        return fout

    def times(f: Any, g: Any = _UNSET) -> Any:
        if g is not _UNSET:
            g = ml.ml_copy(g)
        if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
            f = chebfun2()
            return f
        if ml.ml_bool((ml.ml_bool(ml.isa(f, 'double')) or ml.ml_bool(ml.isa(g, 'double')))):
            f = ml.ml_mtimes(f, g)
        elif ml.ml_bool((ml.ml_bool(ml.isa(f, 'adchebfun2')) and ml.ml_bool(ml.isa(g, 'chebfun2')))):
            f = ml.ml_times(g, f)
        elif ml.ml_bool((ml.ml_bool(ml.isa(f, 'chebfun2')) and ml.ml_bool(ml.isa(g, 'adchebfun2')))):
            g = ml.ml_setfield(g, 'func', ml.ml_times(f, ml.ml_getfield(g, 'func')))
            g = ml.ml_setfield(g, 'jacobian', ml.cellfun(ml.ml_mtimes, ml.ml_getfield(g, 'jacobian'), ml.repmat(ml.ml_cell((f,)), ml.size(ml.ml_getfield(g, 'jacobian'))), 'UniformOutput', ml.false))
            f = g
        else:
            ml.error('ADCHEBFUN2:times', 'Can only multiply an adchebfun2 by a scalar or a chebfun2.')
        return f

    def uplus(f: Any) -> Any:
        return f

    def uminus(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'func', ml.ml_neg(ml.ml_getfield(f, 'func')))
        f = ml.ml_setfield(f, 'jacobian', ml.cellfun(ml.ml_neg, ml.ml_getfield(f, 'jacobian'), 'UniformOutput', ml.false))
        return f

# --- Bound standalone @ClassName/*.m methods ---

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return adchebfun2.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return adchebfun2.plus(other, self)
adchebfun2.__add__ = _dunder_add
adchebfun2.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return adchebfun2.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return adchebfun2.minus(other, self)
adchebfun2.__sub__ = _dunder_sub
adchebfun2.__rsub__ = _dunder_rsub
adchebfun2.__neg__ = lambda self: adchebfun2.uminus(self)
adchebfun2.__pos__ = lambda self: adchebfun2.uplus(self)
def _dunder_mul(self: Any, other: Any) -> Any:
    if isinstance(other, adchebfun2):
        return adchebfun2.times(self, other)
    return adchebfun2.mtimes(self, other)
def _dunder_rmul(self: Any, other: Any) -> Any:
    return adchebfun2.mtimes(other, self)
adchebfun2.__mul__ = _dunder_mul
adchebfun2.__rmul__ = _dunder_rmul
adchebfun2.__matmul__ = lambda self, other: adchebfun2.mtimes(self, other)
adchebfun2.__truediv__ = lambda self, other: adchebfun2.mrdivide(self, other)
