"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@adchebfun/adchebfun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
functionalBlock = LazySymbol('chebfun_target.translated.functionalBlock._class', 'functionalBlock')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class adchebfun(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.func = ml.ml_empty()
        obj.jacobian = ml.ml_empty()
        obj.linearity = 1
        obj.domain = ml.ml_empty()
        obj.jumpLocations = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'adchebfun'):
            return getattr(_arg0_cls, 'adchebfun')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(obj: Any, u: Any = _UNSET, *_varargin: Any) -> Any:
        _nargin = len([_a for _a in (u,) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            return obj
        elif ml.ml_bool(ml.isa(u, 'chebfun')):
            obj = ml.ml_setfield(obj, 'func', u)
            dom = ml.ml_getfield(u, 'domain')
        elif ml.ml_bool(ml.isnumeric(u)):
            obj = ml.ml_setfield(obj, 'func', u)
            if ml.ml_bool(ml.ml_eq(_nargin, 2)):
                dom = ml.ml_cell_get(varargin, 1)
        else:
            obj = ml.ml_setfield(obj, 'func', chebfun(u, *(varargin[0] if varargin else ())))
            dom = ml.ml_getfield(ml.ml_getfield(obj, 'func'), 'domain')
        obj = ml.ml_setfield(obj, 'domain', dom)
        obj = ml.ml_setfield(obj, 'jacobian', operatorBlock.eye(dom))
        return obj

    def abs(f: Any) -> Any:
        ml.error('CHEBFUN:ADCHEBFUN:abs:notDifferentiable', 'ABS() is not Frechet differentiable.')
        return f

    def acos(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_rdivide(ml.ml_neg(1), ml.sqrt(ml.ml_sub(1, ml.ml_power(ml.ml_getfield(f, 'func'), 2)))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.acos(ml.ml_getfield(f, 'func')))
        return f

    def acosd(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_rdivide(ml.ml_neg(ml.ml_mrdivide(180, ml.pi)), ml.sqrt(ml.ml_sub(1, ml.ml_power(ml.ml_getfield(f, 'func'), 2)))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.acosd(ml.ml_getfield(f, 'func')))
        return f

    def acosh(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_rdivide(1, ml.sqrt(ml.ml_sub(ml.ml_power(ml.ml_getfield(f, 'func'), 2), 1))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.acosh(ml.ml_getfield(f, 'func')))
        return f

    def acot(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_rdivide(ml.ml_neg(1), ml.ml_add(1, ml.ml_power(ml.ml_getfield(f, 'func'), 2))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.acot(ml.ml_getfield(f, 'func')))
        return f

    def acotd(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_rdivide(ml.ml_neg(ml.ml_mrdivide(180, ml.pi)), ml.ml_add(1, ml.ml_power(ml.ml_getfield(f, 'func'), 2))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.acotd(ml.ml_getfield(f, 'func')))
        return f

    def acoth(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_rdivide(ml.ml_neg(1), ml.ml_sub(ml.ml_power(ml.ml_getfield(f, 'func'), 2), 1)), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.acoth(ml.ml_getfield(f, 'func')))
        return f

    def acsc(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_rdivide(ml.ml_neg(1), ml.ml_times(ml.abs(ml.ml_getfield(f, 'func')), ml.sqrt(ml.ml_sub(ml.ml_power(ml.ml_getfield(f, 'func'), 2), 1)))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.acsc(ml.ml_getfield(f, 'func')))
        return f

    def acscd(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_rdivide(ml.ml_neg(ml.ml_mrdivide(180, ml.pi)), ml.ml_times(ml.abs(ml.ml_getfield(f, 'func')), ml.sqrt(ml.ml_sub(ml.ml_power(ml.ml_getfield(f, 'func'), 2), 1)))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.acscd(ml.ml_getfield(f, 'func')))
        return f

    def acsch(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_rdivide(ml.ml_neg(1), ml.ml_times(ml.ml_getfield(f, 'func'), ml.sqrt(ml.ml_add(1, ml.ml_power(ml.ml_getfield(f, 'func'), 2))))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.acsch(ml.ml_getfield(f, 'func')))
        return f

    def airy(k: Any, f: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (k, f) if _a is not _UNSET])
        if k is not _UNSET:
            k = ml.ml_copy(k)
        if f is not _UNSET:
            f = ml.ml_copy(f)
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            f = k
            k = 0
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.airy(ml.ml_add(k, 1), ml.ml_getfield(f, 'func')), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.airy(k, ml.ml_getfield(f, 'func')))
        return f

    def asec(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_rdivide(1, ml.ml_times(ml.abs(ml.ml_getfield(f, 'func')), ml.sqrt(ml.ml_sub(ml.ml_power(ml.ml_getfield(f, 'func'), 2), 1)))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.asec(ml.ml_getfield(f, 'func')))
        return f

    def asecd(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_rdivide(ml.ml_mrdivide(180, ml.pi), ml.ml_times(ml.abs(ml.ml_getfield(f, 'func')), ml.sqrt(ml.ml_sub(ml.ml_power(ml.ml_getfield(f, 'func'), 2), 1)))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.asecd(ml.ml_getfield(f, 'func')))
        return f

    def asech(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_rdivide(ml.ml_neg(1), ml.ml_times(ml.ml_getfield(f, 'func'), ml.sqrt(ml.ml_sub(1, ml.ml_power(ml.ml_getfield(f, 'func'), 2))))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.asech(ml.ml_getfield(f, 'func')))
        return f

    def asin(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_rdivide(1, ml.sqrt(ml.ml_sub(1, ml.ml_power(ml.ml_getfield(f, 'func'), 2)))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.asin(ml.ml_getfield(f, 'func')))
        return f

    def asind(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_rdivide(ml.ml_mrdivide(180, ml.pi), ml.sqrt(ml.ml_sub(1, ml.ml_power(ml.ml_getfield(f, 'func'), 2)))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.asind(ml.ml_getfield(f, 'func')))
        return f

    def asinh(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_rdivide(1, ml.sqrt(ml.ml_add(ml.ml_power(ml.ml_getfield(f, 'func'), 2), 1))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.asinh(ml.ml_getfield(f, 'func')))
        return f

    def atan(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(ml.ml_getfield(f, 'func'), 2))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.atan(ml.ml_getfield(f, 'func')))
        return f

    def atand(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_rdivide(ml.ml_mrdivide(180, ml.pi), ml.ml_add(1, ml.ml_power(ml.ml_getfield(f, 'func'), 2))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.atand(ml.ml_getfield(f, 'func')))
        return f

    def atanh(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_rdivide(1, ml.ml_sub(1, ml.ml_power(ml.ml_getfield(f, 'func'), 2))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.atanh(ml.ml_getfield(f, 'func')))
        return f

    def besselj(nu: Any, f: Any = _UNSET) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        tmp = ml.besselj(nu, ml.ml_getfield(f, 'func'))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_add(ml.ml_neg(ml.besselj(ml.ml_add(nu, 1), ml.ml_getfield(f, 'func'))), ml.ml_rdivide(ml.ml_mtimes(nu, tmp), ml.ml_getfield(f, 'func'))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', tmp)
        return f

    def compose(f: Any, g: Any = _UNSET) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        if ml.ml_bool(ml.isa(g, 'adchebfun')):
            E = operatorBlock.compose(ml.ml_getfield(g, 'func'), ml.ml_getfield(f, 'domain'))
            f = ml.ml_setfield(f, 'jacobian', ml.ml_add(ml.ml_mtimes(E, ml.ml_getfield(f, 'jacobian')), ml.ml_mtimes(operatorBlock.mult(ml.ml_mtimes(E, ml.diff(ml.ml_getfield(f, 'func')))), ml.ml_getfield(g, 'jacobian'))))
            f = ml.ml_setfield(f, 'func', ml.compose(ml.ml_getfield(g, 'func'), ml.ml_getfield(f, 'func')))
            f = ml.ml_setfield(f, 'linearity', ml.ml_times(ml.ml_dispatch('iszero', ml.ml_getfield(g, 'jacobian')), ml.ml_getfield(f, 'linearity')))
        else:
            E = operatorBlock.compose(g, ml.ml_getfield(f, 'domain'))
            f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(E, ml.ml_getfield(f, 'jacobian')))
            f = ml.ml_setfield(f, 'func', ml.compose(g, ml.ml_getfield(f, 'func')))
        return f

    def cos(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_neg(ml.sin(ml.ml_getfield(f, 'func'))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.cos(ml.ml_getfield(f, 'func')))
        return f

    def cosd(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_neg(ml.pi), 180), ml.sind(ml.ml_getfield(f, 'func'))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.cosd(ml.ml_getfield(f, 'func')))
        return f

    def cosh(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.sinh(ml.ml_getfield(f, 'func')), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.cosh(ml.ml_getfield(f, 'func')))
        return f

    def cot(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_neg(ml.ml_power(ml.csc(ml.ml_getfield(f, 'func')), 2)), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.cot(ml.ml_getfield(f, 'func')))
        return f

    def cotd(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_mtimes(ml.ml_neg(ml.ml_mrdivide(ml.pi, 180)), ml.ml_power(ml.cscd(ml.ml_getfield(f, 'func')), 2)), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.cotd(ml.ml_getfield(f, 'func')))
        return f

    def coth(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_neg(ml.ml_power(ml.csch(ml.ml_getfield(f, 'func')), 2)), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.coth(ml.ml_getfield(f, 'func')))
        return f

    def csc(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        g = ml.ml_empty()
        g = f
        g = ml.ml_setfield(g, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        g = ml.ml_setfield(g, 'func', ml.csc(ml.ml_getfield(f, 'func')))
        g = ml.ml_setfield(g, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_times(ml.ml_neg(ml.cot(ml.ml_getfield(f, 'func'))), ml.ml_getfield(g, 'func')), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        return g

    def cscd(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        g = ml.ml_empty()
        g = f
        g = ml.ml_setfield(g, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        g = ml.ml_setfield(g, 'func', ml.cscd(ml.ml_getfield(f, 'func')))
        g = ml.ml_setfield(g, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_times(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_neg(ml.pi), 180), ml.cotd(ml.ml_getfield(f, 'func'))), ml.ml_getfield(g, 'func')), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        return g

    def csch(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        g = ml.ml_empty()
        g = f
        g = ml.ml_setfield(g, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        g = ml.ml_setfield(g, 'func', ml.csch(ml.ml_getfield(f, 'func')))
        g = ml.ml_setfield(g, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_times(ml.ml_neg(ml.coth(ml.ml_getfield(f, 'func'))), ml.ml_getfield(g, 'func')), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        return g

    def cumprod(f: Any) -> Any:
        f = ml.exp(ml.cumsum(ml.log(f)))
        return f

    def cumsum(f: Any, k: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (f, k) if _a is not _UNSET])
        if f is not _UNSET:
            f = ml.ml_copy(f)
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            k = 1
        f = ml.ml_setfield(f, 'func', ml.cumsum(ml.ml_getfield(f, 'func'), k))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.cumsum(ml.ml_getfield(f, 'domain'), k), ml.ml_getfield(f, 'jacobian')))
        return f

    def deflationFun(Nu: Any, u: Any = _UNSET, r: Any = _UNSET, p: Any = _UNSET, alp: Any = _UNSET, type: Any = _UNSET) -> Any:
        if Nu is not _UNSET:
            Nu = ml.ml_copy(Nu)
        phiVec = ml.ml_empty()
        u = ml.ml_getfield(u, 'func')
        ffunc = ml.ml_getfield(Nu, 'func')
        if ml.ml_bool(ml.isa(r, 'chebfun')):
            r = ml.mat2cell(r)
        defDeriv = 0
        phiVec = ml.zeros(ml.length(r), 1)
        if ml.ml_bool(ml.strcmp(type, 'L2')):
            for rCounter in ml.ml_iter(ml.ml_colon(1, ml.length(r))):
                ur = ml.ml_sub(u, ml.ml_cell_get(r, rCounter))
                currNorm2 = ml.ml_mpower(ml.norm(ur, 'fro'), 2)
                currRecipNorm = ml.ml_mrdivide(1, currNorm2)
                phiVec = ml.ml_set(phiVec, currRecipNorm, rCounter)
                defDeriv = ml.ml_add(defDeriv, ml.kron(ffunc, ml.ml_mtimes(currRecipNorm, ml.ml_ctranspose(ur)), 'op'))
        else:
            D = operatorBlock.diff(ml.ml_getfield(u, 'domain'))
            for rCounter in ml.ml_iter(ml.ml_colon(1, ml.length(r))):
                ur = ml.ml_sub(u, ml.ml_cell_get(r, rCounter))
                dur = ml.diff(ur)
                currNorm2 = ml.ml_add(ml.ml_mpower(ml.norm(ur, 'fro'), 2), ml.ml_mpower(ml.norm(ml.diff(ur), 'fro'), 2))
                currRecipNorm = ml.ml_mrdivide(1, currNorm2)
                phiVec = ml.ml_set(phiVec, currRecipNorm, rCounter)
                defDeriv = ml.ml_add(ml.ml_add(defDeriv, ml.kron(ffunc, ml.ml_mtimes(currRecipNorm, ml.ml_ctranspose(ur)), 'op')), ml.ml_mtimes(ml.kron(ffunc, ml.ml_mtimes(currRecipNorm, ml.ml_ctranspose(dur)), 'op'), D))
        phi = ml.prod(phiVec)
        normFun = ml.ml_mpower(phi, ml.ml_mrdivide(p, 2))
        defDeriv = ml.ml_mtimes(ml.ml_mtimes(p, normFun), defDeriv)
        Nu = ml.ml_setfield(Nu, 'jacobian', ml.ml_sub(ml.ml_mtimes(ml.ml_getfield(Nu, 'jacobian'), ml.ml_add(normFun, alp)), defDeriv))
        Nu = ml.ml_setfield(Nu, 'func', ml.ml_mtimes(ffunc, ml.ml_add(alp, normFun)))
        return Nu

    def deriv(f: Any, xx: Any = _UNSET, *_varargin: Any) -> Any:
        _nargin = len([_a for _a in (f, xx) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        if ml.ml_bool(ml.isempty(f)):
            return f
        m = 1
        if ml.ml_bool(ml.ml_eq(_nargin, 3)):
            if ml.ml_bool(ml.isnumeric(ml.ml_cell_get(varargin, 1))):
                m = ml.ml_cell_get(varargin, 1)
                varargin = ml.ml_cell()
            else:
                m = 1
        elif ml.ml_bool(ml.ml_eq(_nargin, 4)):
            m = ml.ml_cell_get(varargin, 2)
            varargin = ml.ml_cell_set(varargin, ml.ml_empty(), 2)
        if ml.ml_bool(ml.ml_eq(m, 0)):
            f = ml.feval(f, xx, *(varargin[0] if varargin else ()))
        else:
            f = ml.feval(ml.diff(f, m), xx, *(varargin[0] if varargin else ()))
        return f

    def diff(f: Any, k: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (f, k) if _a is not _UNSET])
        if f is not _UNSET:
            f = ml.ml_copy(f)
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            k = 1
        f = ml.ml_setfield(f, 'func', ml.diff(ml.ml_getfield(f, 'func'), k))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.diff(ml.ml_getfield(f, 'domain'), k), ml.ml_getfield(f, 'jacobian')))
        return f

    def ellipj(f: Any, m: Any = _UNSET) -> Any:
        _nargout = ml.nargout()
        with ml.nargout_context(1):
            if f is not _UNSET:
                f = ml.ml_copy(f)
            sm = ml.ml_empty()
            cm = ml.ml_empty()
            dm = ml.ml_empty()
            if ml.ml_bool(ml.ml_not(ml.isa(f, 'adchebfun'))):
                ml.error('CHEBFUN:ADCHEBFUN:ellipj:badInput', ml.ml_horzcat('Currently, ADCHEBFUN only supports calls to ELLIPJ() ', 'where the first input is a ADCHEBFUN.'))
            sm = f
            sm = ml.ml_setfield(sm, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
            cm = sm
            dm = sm
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ellipj, ml.ml_getfield(f, 'func'), m)
            smtemp = _out_0
            cmtemp = _out_1
            dmtemp = _out_2
            sm = ml.ml_setfield(sm, 'func', smtemp)
            sm = ml.ml_setfield(sm, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_times(cmtemp, dmtemp), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
            if ml.ml_bool(ml.ml_ge(_nargout, 2)):
                cm = ml.ml_setfield(cm, 'func', cmtemp)
                cm = ml.ml_setfield(cm, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_times(ml.ml_neg(smtemp), dmtemp), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
                if ml.ml_bool(ml.ml_gt(_nargout, 2)):
                    dm = ml.ml_setfield(dm, 'func', dmtemp)
                    dm = ml.ml_setfield(dm, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_times(ml.ml_times(ml.ml_neg(m), smtemp), cmtemp), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
            return ml.ml_return_n(_nargout, sm, cm, dm)

    def erf(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_mrdivide(ml.ml_mtimes(2, ml.exp(ml.ml_neg(ml.ml_power(ml.ml_getfield(f, 'func'), 2)))), ml.sqrt(ml.pi)), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.erf(ml.ml_getfield(f, 'func')))
        return f

    def erfc(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_neg(2), ml.exp(ml.ml_neg(ml.ml_power(ml.ml_getfield(f, 'func'), 2)))), ml.sqrt(ml.pi)), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.erfc(ml.ml_getfield(f, 'func')))
        return f

    def erfcinv(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.erfcinv(ml.ml_getfield(f, 'func')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_neg(ml.exp(ml.ml_power(ml.ml_getfield(f, 'func'), 2))), ml.sqrt(ml.pi)), 2), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        return f

    def erfcx(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        g = ml.ml_empty()
        g = f
        g = ml.ml_setfield(g, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        g = ml.ml_setfield(g, 'func', ml.erfcx(ml.ml_getfield(f, 'func')))
        g = ml.ml_setfield(g, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_add(ml.ml_mrdivide(ml.ml_neg(2), ml.sqrt(ml.pi)), ml.ml_times(ml.ml_mtimes(2, ml.ml_getfield(f, 'func')), ml.ml_getfield(g, 'func'))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        return g

    def erfinv(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.erfinv(ml.ml_getfield(f, 'func')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_mrdivide(ml.ml_mtimes(ml.exp(ml.ml_power(ml.ml_getfield(f, 'func'), 2)), ml.sqrt(ml.pi)), 2), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        return f

    def exp(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.exp(ml.ml_getfield(f, 'func')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_getfield(f, 'func'), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        return f

    def expm1(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.exp(ml.ml_getfield(f, 'func')), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.expm1(ml.ml_getfield(f, 'func')))
        return f

    def feval(f: Any, x: Any = _UNSET, *_varargin: Any) -> Any:
        _nargin = len([_a for _a in (f, x) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if f is not _UNSET:
            f = ml.ml_copy(f)
        if ml.ml_bool(ml.ml_not((ml.ml_bool(ml.isnumeric(x)) or ml.ml_bool(ml.ischar(x))))):
            f = ml.compose(f, x)
            return f
        E = functionalBlock.feval(x, ml.ml_getfield(f, 'domain'), *(varargin[0] if varargin else ()))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(E, ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.feval(ml.ml_getfield(f, 'func'), x))
        if ml.ml_bool(ml.ml_gt(_nargin, 2)):
            f = ml.ml_setfield(f, 'domain', ml.union(ml.ml_getfield(f, 'domain'), x))
            f = ml.ml_setfield(f, 'jumpLocations', ml.union(ml.ml_getfield(f, 'jumpLocations'), x))
        return f

    def fred(K: Any, f: Any = _UNSET, *_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'func', ml.ml_dispatch('fred', K, ml.ml_getfield(f, 'func')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.fred(K, ml.ml_getfield(f, 'domain'), *(varargin[0] if varargin else ())), ml.ml_getfield(f, 'jacobian')))
        return f

    def get(f: Any, prop: Any = _UNSET, pos: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (f, prop, pos) if _a is not _UNSET])
        out = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 2)):
            if ml.ml_bool(ml.strcmp(prop, 'jumpLocations')):
                ml.error('Must specify position.')
            else:
                out = ml.ml_vertcat(ml.ml_getfield(f, str(prop)))
        else:
            out = ml.ml_getfield(ml.ml_get(f, pos), str(prop))
        return out

    def getElement(f: Any, pos: Any = _UNSET) -> Any:
        out = ml.ml_empty()
        out = ml.ml_get(f, pos)
        return out

    def heaviside(f: Any) -> Any:
        ml.error('CHEBFUN:ADCHEBFUN:heaviside:notDifferentiable', 'HEAVISIDE() is not Frechet differentiable.')
        return f

    def hscale(f: Any) -> Any:
        out = ml.ml_empty()
        out = ml.ml_dispatch('hscale', ml.ml_getfield(f, 'func'))
        return out

    def innerProduct(f: Any, g: Any = _UNSET) -> Any:
        f = ml.sum(ml.ml_times(f, g))
        return f

    def integral(*_varargin: Any) -> Any:
        _nargout = ml.nargout()
        with ml.nargout_context(1):
            varargin = [list(_varargin)] if _varargin else []
            varargout = ml.ml_cell()
            _cell_idx = ml.ml_colon(1, _nargout)
            varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.sum, *(varargin[0] if varargin else ())), _cell_idx)
            return ml.ml_unpack_varargout(varargout, _nargout)

    def isLinear(f: Any) -> Any:
        isl = ml.ml_empty()
        isl = ml.all(ml.ml_getfield(f, 'linearity'))
        return isl

    def jump(u: Any, x: Any = _UNSET, c: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (u, x, c) if _a is not _UNSET])
        if u is not _UNSET:
            u = ml.ml_copy(u)
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            c = 0
        u = ml.ml_setfield(u, 'domain', ml.union(ml.ml_getfield(u, 'domain'), x))
        u = ml.ml_setfield(u, 'func', ml.ml_dispatch('jump', ml.ml_getfield(u, 'func'), x, c))
        u = ml.ml_setfield(u, 'jacobian', ml.ml_mtimes(functionalBlock.jump(x, ml.ml_getfield(u, 'domain'), 0), ml.ml_getfield(u, 'jacobian')))
        u = ml.ml_setfield(u, 'jumpLocations', ml.union(ml.ml_getfield(u, 'jumpLocations'), x))
        return u

    def log(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_rdivide(1, ml.ml_getfield(f, 'func')), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.log(ml.ml_getfield(f, 'func')))
        f = ml.ml_dispatch('updateDomain', f)
        return f

    def log1p(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_rdivide(1, ml.ml_add(ml.ml_getfield(f, 'func'), 1)), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.log1p(ml.ml_getfield(f, 'func')))
        f = ml.ml_dispatch('updateDomain', f)
        return f

    def log2(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_rdivide(1, ml.ml_mtimes(ml.log(2), ml.ml_getfield(f, 'func'))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.log2(ml.ml_getfield(f, 'func')))
        f = ml.ml_dispatch('updateDomain', f)
        return f

    def log10(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_rdivide(1, ml.ml_mtimes(ml.log(10), ml.ml_getfield(f, 'func'))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.log10(ml.ml_getfield(f, 'func')))
        f = ml.ml_dispatch('updateDomain', f)
        return f

    def loglog(f: Any, *_varargin: Any) -> Any:
        _nargout = ml.nargout()
        with ml.nargout_context(1):
            varargin = [list(_varargin)] if _varargin else []
            varargout = ml.ml_cell()
            _cell_idx = ml.ml_colon(1, _nargout)
            varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.ml_dispatch, 'loglog', ml.ml_getfield(f, 'func'), *(varargin[0] if varargin else ())), _cell_idx)
            return ml.ml_unpack_varargout(varargout, _nargout)

    def mean(f: Any) -> Any:
        dom = ml.ml_getfield(f, 'domain')
        infEnds = ml.isinf(ml.ml_get(dom, ml.ml_horzcat(1, ml.ml_end(dom, 0, 1))))
        if ml.ml_bool(ml.any(infEnds)):
            ml.error('CHEBFUN:ADCHEBFUN:mean:domain', 'The adchebfun/mean() method only supports finite domains')
        f = ml.ml_mrdivide(ml.sum(f), ml.diff(ml.ml_get(dom, ml.ml_horzcat(1, ml.ml_end(dom, 0, 1)))))
        return f

    def minus(f: Any, g: Any = _UNSET) -> Any:
        f = ml.ml_add(f, ml.ml_neg(g))
        return f

    def mrdivide(f: Any, g: Any = _UNSET) -> Any:
        if ml.ml_bool(ml.isnumeric(g)):
            f = ml.ml_rdivide(f, g)
        else:
            ml.error('CHEBFUN:ADCHEBFUN:mrdivide:dims', ml.ml_horzcat('Matrix dimensions must agree. Use f./g to divide ', 'ADCHEBFUN objects.'))
        return f

    def mtimes(f: Any, g: Any = _UNSET) -> Any:
        if ml.ml_bool((ml.ml_bool(ml.isnumeric(f)) or ml.ml_bool(ml.isnumeric(g)))):
            f = ml.ml_times(f, g)
        else:
            ml.error('CHEBFUN:ADCHEBFUN:mtimes:dims', ml.ml_horzcat('Matrix dimensions must agree. Use f.*g to multiply ', 'two ADCHEBFUN or CHEBFUN objects.'))
        return f

    def norm(f: Any, *_varargin: Any) -> Any:
        _nargout = ml.nargout()
        with ml.nargout_context(1):
            _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
            varargin = [list(_varargin)] if _varargin else []
            if f is not _UNSET:
                f = ml.ml_copy(f)
            varargout = ml.ml_cell()
            if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 1)) or ml.ml_bool(ml.strcmp(ml.ml_cell_get(varargin, 1), 'fro')))) or ml.ml_bool(ml.ml_eq(ml.ml_cell_get(varargin, 1), 2)))):
                f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
                f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(functionalBlock.inner(ml.ml_getfield(f, 'func'), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
                f = ml.ml_setfield(f, 'func', ml.norm(ml.ml_getfield(f, 'func'), 2))
                f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(ml.ml_getfield(f, 'jacobian'), ml.ml_mrdivide(1, ml.ml_getfield(f, 'func'))))
                varargout = ml.ml_cell_set(varargout, f, 1)
            else:
                _cell_idx = ml.ml_colon(1, _nargout)
                varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.norm, ml.ml_getfield(f, 'func'), *(varargin[0] if varargin else ())), _cell_idx)
            return ml.ml_unpack_varargout(varargout, _nargout)

    def plot(f: Any, *_varargin: Any) -> Any:
        _nargout = ml.nargout()
        with ml.nargout_context(1):
            varargin = [list(_varargin)] if _varargin else []
            varargout = ml.ml_cell()
            _cell_idx = ml.ml_colon(1, _nargout)
            varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.ml_dispatch, 'plot', ml.ml_getfield(f, 'func'), *(varargin[0] if varargin else ())), _cell_idx)
            return ml.ml_unpack_varargout(varargout, _nargout)

    def plus(f: Any, g: Any = _UNSET) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        if g is not _UNSET:
            g = ml.ml_copy(g)
        if ml.ml_bool((ml.ml_bool(ml.ml_ne(ml.numel(f), ml.numel(g))) or ml.ml_bool(ml.ml_gt(ml.numel(f), 1)))):
            f = ml.ml_dispatch('vectorizeOp', f, g, ml.ml_add)
            return f
        if ml.ml_bool(ml.ml_not(ml.isa(f, 'adchebfun'))):
            g = ml.ml_setfield(g, 'func', ml.ml_add(f, ml.ml_getfield(g, 'func')))
            f = g
        elif ml.ml_bool(ml.ml_not(ml.isa(g, 'adchebfun'))):
            f = ml.ml_setfield(f, 'func', ml.ml_add(ml.ml_getfield(f, 'func'), g))
        else:
            f = ml.ml_setfield(f, 'linearity', ml.ml_and(ml.ml_getfield(f, 'linearity'), ml.ml_getfield(g, 'linearity')))
            f = ml.ml_setfield(f, 'func', ml.ml_add(ml.ml_getfield(f, 'func'), ml.ml_getfield(g, 'func')))
            f = ml.ml_setfield(f, 'jumpLocations', ml.union(ml.ml_getfield(f, 'jumpLocations'), ml.ml_getfield(g, 'jumpLocations')))
            f = ml.ml_setfield(f, 'jacobian', ml.ml_add(ml.ml_getfield(f, 'jacobian'), ml.ml_getfield(g, 'jacobian')))
        f = ml.ml_dispatch('updateDomain', f)
        return f

    def pow2(f: Any) -> Any:
        f = ml.ml_power(2, f)
        return f

    def power(f: Any, b: Any = _UNSET) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        if b is not _UNSET:
            b = ml.ml_copy(b)
        if ml.ml_bool((ml.ml_bool(ml.isa(f, 'adchebfun')) and ml.ml_bool(ml.isa(b, 'adchebfun')))):
            f = ml.ml_setfield(f, 'linearity', ml.ml_and(ml.ml_and(ml.ml_and(ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')), ml.ml_dispatch('iszero', ml.ml_getfield(b, 'jacobian'))), ml.ml_getfield(f, 'linearity')), ml.ml_getfield(b, 'linearity')))
            tmp = ml.ml_power(ml.ml_getfield(f, 'func'), ml.ml_getfield(b, 'func'))
            f = ml.ml_setfield(f, 'jacobian', ml.ml_add(ml.ml_mtimes(operatorBlock.mult(ml.ml_times(ml.ml_getfield(b, 'func'), ml.ml_power(ml.ml_getfield(f, 'func'), ml.ml_sub(ml.ml_getfield(b, 'func'), 1))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')), ml.ml_mtimes(operatorBlock.mult(ml.ml_times(tmp, ml.log(ml.ml_getfield(f, 'func'))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(b, 'jacobian'))))
            f = ml.ml_setfield(f, 'func', tmp)
        elif ml.ml_bool(ml.isa(f, 'adchebfun')):
            if ml.ml_bool(ml.isnumeric(b)):
                if ml.ml_bool(ml.ml_eq(b, 1)):
                    return f
                elif ml.ml_bool(ml.ml_eq(b, 0)):
                    f = ml.ml_setfield(f, 'func', ml.ml_power(ml.ml_getfield(f, 'func'), 0))
                    f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(0, ml.ml_getfield(f, 'jacobian')))
                    f = ml.ml_setfield(f, 'linearity', ml.true)
                    return f
            f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
            f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_times(b, ml.ml_power(ml.ml_getfield(f, 'func'), ml.ml_sub(b, 1))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
            f = ml.ml_setfield(f, 'func', ml.ml_power(ml.ml_getfield(f, 'func'), b))
        elif ml.ml_bool(ml.isa(b, 'adchebfun')):
            b = ml.ml_setfield(b, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(b, 'jacobian')))
            b = ml.ml_setfield(b, 'func', ml.ml_power(f, ml.ml_getfield(b, 'func')))
            b = ml.ml_setfield(b, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_times(ml.ml_getfield(b, 'func'), ml.log(f)), ml.ml_getfield(b, 'domain')), ml.ml_getfield(b, 'jacobian')))
            f = b
        f = ml.ml_dispatch('updateDomain', f)
        return f

    def prod(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.sum(ml.log(f))
        f = ml.ml_setfield(f, 'func', ml.exp(ml.ml_getfield(f, 'func')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(ml.ml_getfield(f, 'func'), ml.ml_getfield(f, 'jacobian')))
        return f

    def rdivide(f: Any, g: Any = _UNSET) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        if g is not _UNSET:
            g = ml.ml_copy(g)
        if ml.ml_bool((ml.ml_bool(ml.isnumeric(g)) or ml.ml_bool(ml.ml_not(ml.isa(g, 'adchebfun'))))):
            f = ml.ml_times(f, ml.ml_rdivide(1, g))
        elif ml.ml_bool((ml.ml_bool(ml.isnumeric(f)) or ml.ml_bool(ml.ml_not(ml.isa(f, 'adchebfun'))))):
            tmp = ml.ml_rdivide(1, ml.ml_getfield(g, 'func'))
            g = ml.ml_setfield(g, 'func', ml.ml_times(f, tmp))
            g = ml.ml_setfield(g, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(g, 'jacobian')))
            g = ml.ml_setfield(g, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_times(ml.ml_neg(f), ml.ml_power(tmp, 2)), ml.ml_getfield(g, 'domain')), ml.ml_getfield(g, 'jacobian')))
            g = ml.ml_dispatch('updateDomain', g)
            f = g
        else:
            tmp = ml.ml_rdivide(1, ml.ml_getfield(g, 'func'))
            f = ml.ml_setfield(f, 'jacobian', ml.ml_sub(ml.ml_mtimes(operatorBlock.mult(tmp, ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')), ml.ml_mtimes(operatorBlock.mult(ml.ml_times(ml.ml_getfield(f, 'func'), ml.ml_power(tmp, 2)), ml.ml_getfield(g, 'domain')), ml.ml_getfield(g, 'jacobian'))))
            f = ml.ml_setfield(f, 'func', ml.ml_times(ml.ml_getfield(f, 'func'), tmp))
            f = ml.ml_setfield(f, 'linearity', ml.ml_and(ml.ml_and(ml.ml_getfield(f, 'linearity'), ml.ml_dispatch('iszero', ml.ml_getfield(g, 'jacobian'))), ml.ml_or(ml.all(ml.ml_dispatch('iszero', ml.ml_getfield(g, 'jacobian'))), ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))))
            f = ml.ml_dispatch('updateDomain', f)
        return f

    def seed(u: Any, k: Any = _UNSET, v: Any = _UNSET) -> Any:
        if u is not _UNSET:
            u = ml.ml_copy(u)
        blocks = ml.ml_empty()
        dom = ml.ml_getfield(u, 'domain')
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(v), 1)) and ml.ml_bool(ml.ml_lt(v, 2)))):
            if ml.ml_bool(v):
                u = ml.ml_setfield(u, 'jacobian', operatorBlock.eye(dom))
            else:
                u = ml.ml_setfield(u, 'jacobian', chebfun(1, dom))
            u = ml.ml_setfield(u, 'linearity', 1)
        else:
            if ml.ml_bool(ml.ml_eq(ml.numel(v), 1)):
                m = v
                v = ml.ml_true(1, m)
            else:
                m = ml.numel(v)
            blocks = ml.cell(1, m)
            blocks = ml.ml_set(blocks, ml.ml_cell((operatorBlock.zeros(dom),)), 1, v)
            blocks = ml.ml_set(blocks, ml.ml_cell((chebfun(0, dom),)), 1, ml.ml_not(v))
            if ml.ml_bool(ml.ml_get(v, k)):
                blocks = ml.ml_cell_set(blocks, operatorBlock.eye(dom), 1, k)
            else:
                blocks = ml.ml_cell_set(blocks, chebfun(1, dom), 1, k)
            u = ml.ml_setfield(u, 'jacobian', chebmatrix(blocks))
            u = ml.ml_setfield(u, 'linearity', ml.ones(1, m))
        return u

    def sec(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        g = ml.ml_empty()
        g = f
        g = ml.ml_setfield(g, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        g = ml.ml_setfield(g, 'func', ml.sec(ml.ml_getfield(f, 'func')))
        g = ml.ml_setfield(g, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_times(ml.tan(ml.ml_getfield(f, 'func')), ml.ml_getfield(g, 'func')), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        return g

    def secd(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        g = ml.ml_empty()
        g = f
        g = ml.ml_setfield(g, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        g = ml.ml_setfield(g, 'func', ml.secd(ml.ml_getfield(f, 'func')))
        g = ml.ml_setfield(g, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_times(ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 180), ml.tand(ml.ml_getfield(f, 'func'))), ml.ml_getfield(g, 'func')), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        return g

    def sech(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        g = ml.ml_empty()
        g = f
        g = ml.ml_setfield(g, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        g = ml.ml_setfield(g, 'func', ml.sech(ml.ml_getfield(f, 'func')))
        g = ml.ml_setfield(g, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_times(ml.ml_neg(ml.tanh(ml.ml_getfield(f, 'func'))), ml.ml_getfield(g, 'func')), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        return g

    def semilogx(f: Any, *_varargin: Any) -> Any:
        _nargout = ml.nargout()
        with ml.nargout_context(1):
            varargin = [list(_varargin)] if _varargin else []
            varargout = ml.ml_cell()
            _cell_idx = ml.ml_colon(1, _nargout)
            varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.ml_dispatch, 'semilogx', ml.ml_getfield(f, 'func'), *(varargin[0] if varargin else ())), _cell_idx)
            return ml.ml_unpack_varargout(varargout, _nargout)

    def semilogy(f: Any, *_varargin: Any) -> Any:
        _nargout = ml.nargout()
        with ml.nargout_context(1):
            varargin = [list(_varargin)] if _varargin else []
            varargout = ml.ml_cell()
            _cell_idx = ml.ml_colon(1, _nargout)
            varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.ml_dispatch, 'semilogy', ml.ml_getfield(f, 'func'), *(varargin[0] if varargin else ())), _cell_idx)
            return ml.ml_unpack_varargout(varargout, _nargout)

    def sin(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.cos(ml.ml_getfield(f, 'func')), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.sin(ml.ml_getfield(f, 'func')))
        return f

    def sinc(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        Jop = (lambda u: ml.ml_rdivide(ml.ml_sub(ml.ml_times(u, ml.cos(u)), ml.sin(u)), ml.ml_power(u, 2)))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.compose(ml.ml_getfield(f, 'func'), Jop), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.ml_dispatch('sinc', ml.ml_getfield(f, 'func')))
        return f

    def sind(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 180), ml.cosd(ml.ml_getfield(f, 'func'))), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.sind(ml.ml_getfield(f, 'func')))
        return f

    def sinh(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.cosh(ml.ml_getfield(f, 'func')), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.sinh(ml.ml_getfield(f, 'func')))
        return f

    def sqrt(f: Any) -> Any:
        f = ml.ml_power(f, 0.5)
        return f

    def subsref(f: Any, index: Any = _UNSET) -> Any:
        if index is not _UNSET:
            index = ml.ml_copy(index)
        out = ml.ml_empty()
        _switch_val = ml.ml_getfield(ml.ml_get(index, 1), 'type')
        if ml.ml_switch_match(_switch_val, '()'):
            out = ml.feval(f, *ml.ml_cell_expand(ml.ml_getfield(index, 'subs')))
        elif ml.ml_switch_match(_switch_val, '{}'):
            out = ml.ml_get(f, ml.ml_cell_get(ml.ml_getfield(index, 'subs', False), 1))
        elif ml.ml_switch_match(_switch_val, '.'):
            out = ml.ml_getfield(f, str(ml.ml_getfield(ml.ml_get(index, 1), 'subs')))
            if ml.ml_bool(ml.ml_gt(ml.numel(index), 1)):
                index = ml.ml_set(index, ml.ml_empty(), 1)
                out = ml.ml_dispatch('subsref', out, index)
        return out

    def sum(f: Any, a: Any = _UNSET, b: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (f, a, b) if _a is not _UNSET])
        if f is not _UNSET:
            f = ml.ml_copy(f)
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            f = ml.ml_setfield(f, 'func', ml.sum(ml.ml_getfield(f, 'func')))
            f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(functionalBlock.sum(ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        elif ml.ml_bool(ml.ml_eq(_nargin, 3)):
            if ml.ml_bool((ml.ml_bool(ml.ml_lt(a, ml.ml_get(ml.ml_getfield(f, 'domain', False), 1))) or ml.ml_bool(ml.ml_gt(b, ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1)))))):
                ml.error('CHEBFUN:ADCHEBFUN:sum:domain', ml.ml_horzcat('Domain passed to SUM must be a subdomain of ', 'the original domain.'))
            f = ml.cumsum(f)
            f = ml.ml_sub(ml.feval(f, b), ml.feval(f, a))
        else:
            ml.error('CHEBFUN:ADCHEBFUN:sum:nargin', 'The sum method of ADCHEBFUN expects one or three inputs.')
        return f

    def tan(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_power(ml.sec(ml.ml_getfield(f, 'func')), 2), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.tan(ml.ml_getfield(f, 'func')))
        return f

    def tand(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 180), ml.ml_power(ml.secd(ml.ml_getfield(f, 'func')), 2)), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.tand(ml.ml_getfield(f, 'func')))
        return f

    def tanh(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'linearity', ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(ml.ml_power(ml.sech(ml.ml_getfield(f, 'func')), 2), ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
        f = ml.ml_setfield(f, 'func', ml.tanh(ml.ml_getfield(f, 'func')))
        return f

    def times(f: Any, g: Any = _UNSET) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        if g is not _UNSET:
            g = ml.ml_copy(g)
        if ml.ml_bool((ml.ml_bool(ml.ml_ne(ml.numel(f), ml.numel(g))) or ml.ml_bool(ml.ml_gt(ml.numel(f), 1)))):
            f = ml.ml_dispatch('vectorizeOp', f, g, ml.ml_times)
            return f
        if ml.ml_bool(ml.isnumeric(g)):
            f = ml.ml_setfield(f, 'func', ml.ml_mtimes(ml.ml_getfield(f, 'func'), g))
            f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(ml.ml_getfield(f, 'jacobian'), g))
        elif ml.ml_bool(ml.isnumeric(f)):
            g = ml.ml_setfield(g, 'func', ml.ml_mtimes(f, ml.ml_getfield(g, 'func')))
            g = ml.ml_setfield(g, 'jacobian', ml.ml_mtimes(f, ml.ml_getfield(g, 'jacobian')))
            f = g
        elif ml.ml_bool(ml.ml_not(ml.isa(g, 'adchebfun'))):
            f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.mult(g, ml.ml_getfield(f, 'domain')), ml.ml_getfield(f, 'jacobian')))
            f = ml.ml_setfield(f, 'func', ml.ml_times(ml.ml_getfield(f, 'func'), g))
            f = ml.ml_dispatch('updateDomain', f)
        elif ml.ml_bool(ml.ml_not(ml.isa(f, 'adchebfun'))):
            g = ml.ml_setfield(g, 'jacobian', ml.ml_mtimes(operatorBlock.mult(f, ml.ml_getfield(g, 'domain')), ml.ml_getfield(g, 'jacobian')))
            g = ml.ml_setfield(g, 'func', ml.ml_times(f, ml.ml_getfield(g, 'func')))
            g = ml.ml_dispatch('updateDomain', g)
            f = g
        else:
            f = ml.ml_setfield(f, 'jacobian', ml.ml_add(ml.ml_mtimes(operatorBlock.mult(ml.ml_getfield(f, 'func'), ml.ml_getfield(f, 'domain')), ml.ml_getfield(g, 'jacobian')), ml.ml_mtimes(operatorBlock.mult(ml.ml_getfield(g, 'func'), ml.ml_getfield(g, 'domain')), ml.ml_getfield(f, 'jacobian'))))
            f = ml.ml_setfield(f, 'func', ml.ml_times(ml.ml_getfield(f, 'func'), ml.ml_getfield(g, 'func')))
            f = ml.ml_setfield(f, 'linearity', ml.ml_and(ml.ml_and(ml.ml_getfield(f, 'linearity'), ml.ml_getfield(g, 'linearity')), ml.ml_or((ml.ml_bool(ml.all(ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')))) or ml.ml_bool(ml.all(ml.ml_dispatch('iszero', ml.ml_getfield(g, 'jacobian'))))), ml.ml_and(ml.ml_dispatch('iszero', ml.ml_getfield(f, 'jacobian')), ml.ml_dispatch('iszero', ml.ml_getfield(g, 'jacobian'))))))
            f = ml.ml_dispatch('updateDomain', f)
        return f

    def uminus(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
            _nested_tmp = ml.ml_setfield(ml.ml_get(f, k), 'func', ml.ml_neg(ml.ml_getfield(ml.ml_get(f, k), 'func')))
            f = ml.ml_set(f, _nested_tmp, k)
            _nested_tmp = ml.ml_setfield(ml.ml_get(f, k), 'jacobian', ml.ml_neg(ml.ml_getfield(ml.ml_get(f, k), 'jacobian')))
            f = ml.ml_set(f, _nested_tmp, k)
        return f

    def uplus(f: Any) -> Any:
        return f

    def volt(K: Any, f: Any = _UNSET, *_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'func', ml.ml_dispatch('volt', K, ml.ml_getfield(f, 'func')))
        f = ml.ml_setfield(f, 'jacobian', ml.ml_mtimes(operatorBlock.volt(K, ml.ml_getfield(f, 'domain'), *(varargin[0] if varargin else ())), ml.ml_getfield(f, 'jacobian')))
        return f

    def vscale(f: Any) -> Any:
        out = ml.ml_empty()
        out = ml.ml_dispatch('vscale', ml.ml_getfield(f, 'func'))
        return out

    def updateDomain(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        if ml.ml_bool(ml.isa(ml.ml_getfield(f, 'func'), 'chebfun')):
            f = ml.ml_setfield(f, 'domain', ml.union(ml.ml_getfield(f, 'domain'), ml.ml_getfield(ml.ml_getfield(f, 'func'), 'domain')))
        f = ml.ml_setfield(f, 'domain', ml.union(ml.ml_getfield(f, 'domain'), ml.ml_getfield(ml.ml_getfield(f, 'jacobian'), 'domain')))
        _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(f, 'jacobian'), 'domain', ml.ml_getfield(f, 'domain'))
        f = ml.ml_setfield(f, 'jacobian', _nested_tmp)
        return f

    def vectorizeOp(f: Any, g: Any = _UNSET, op: Any = _UNSET) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        if g is not _UNSET:
            g = ml.ml_copy(g)
        out = ml.ml_empty()
        if ml.ml_bool(ml.isa(f, 'adchebfun')):
            out = f
            if ml.ml_bool(ml.ml_not(ml.isa(g, 'adchebfun'))):
                g = adchebfun(g, ml.ml_getfield(f, 'domain'))
        else:
            f = adchebfun(f, ml.ml_getfield(g, 'domain'))
            out = g
        nf = ml.numel(f)
        ng = ml.numel(g)
        if ml.ml_bool(ml.ml_eq(ng, nf)):
            for k in ml.ml_iter(ml.ml_colon(1, ng)):
                out = ml.ml_set(out, ml.ml_get(op, ml.ml_get(f, k), ml.ml_get(g, k)), k)
        elif ml.ml_bool(ml.ml_eq(ng, 1)):
            for k in ml.ml_iter(ml.ml_colon(1, nf)):
                out = ml.ml_set(out, ml.ml_get(op, ml.ml_get(f, k), g), k)
        elif ml.ml_bool(ml.ml_eq(nf, 1)):
            for k in ml.ml_iter(ml.ml_colon(1, ng)):
                out = ml.ml_set(out, ml.ml_get(op, f, ml.ml_get(g, k)), k)
        else:
            ml.error('CHEBFUN:ADCHEBFUN:vectorizeOp:dimagree', 'Matrix dimensions must agree.')
        return out

# --- Bound standalone @ClassName/*.m methods ---
from . import domain as _m_domain
adchebfun.domain = _m_domain.domain
from . import taylorTesting as _m_taylorTesting
adchebfun.taylorTesting = staticmethod(_m_taylorTesting.taylorTesting)
from . import taylorTestingBinary as _m_taylorTestingBinary
adchebfun.taylorTestingBinary = staticmethod(_m_taylorTestingBinary.taylorTestingBinary)
from . import testUnary as _m_testUnary
adchebfun.testUnary = staticmethod(_m_testUnary.testUnary)
from . import valueTesting as _m_valueTesting
adchebfun.valueTesting = staticmethod(_m_valueTesting.valueTesting)
from . import valueTestingBinary as _m_valueTestingBinary
adchebfun.valueTestingBinary = staticmethod(_m_valueTestingBinary.valueTestingBinary)

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return adchebfun.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return adchebfun.plus(other, self)
adchebfun.__add__ = _dunder_add
adchebfun.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return adchebfun.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return adchebfun.minus(other, self)
adchebfun.__sub__ = _dunder_sub
adchebfun.__rsub__ = _dunder_rsub
adchebfun.__neg__ = lambda self: adchebfun.uminus(self)
adchebfun.__pos__ = lambda self: adchebfun.uplus(self)
def _dunder_mul(self: Any, other: Any) -> Any:
    if isinstance(other, adchebfun):
        return adchebfun.times(self, other)
    return adchebfun.mtimes(self, other)
def _dunder_rmul(self: Any, other: Any) -> Any:
    return adchebfun.mtimes(other, self)
adchebfun.__mul__ = _dunder_mul
adchebfun.__rmul__ = _dunder_rmul
adchebfun.__matmul__ = lambda self, other: adchebfun.mtimes(self, other)
def _dunder_truediv(self: Any, other: Any) -> Any:
    if isinstance(other, adchebfun):
        return adchebfun.rdivide(self, other)
    return adchebfun.mrdivide(self, other)
def _dunder_rtruediv(self: Any, other: Any) -> Any:
    return adchebfun.rdivide(other, self)
adchebfun.__truediv__ = _dunder_truediv
adchebfun.__rtruediv__ = _dunder_rtruediv
adchebfun.__pow__ = lambda self, other: adchebfun.power(self, other)
adchebfun.__rpow__ = lambda self, other: adchebfun.power(other, self)
adchebfun.__call__ = lambda self, *args: adchebfun.feval(self, *args)
