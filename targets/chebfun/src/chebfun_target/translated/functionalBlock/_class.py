"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@functionalBlock/functionalBlock.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated.linBlock._class import linBlock as linBlock
from chebfun_target.translated._lazy import LazySymbol
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class functionalBlock(linBlock):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'functionalBlock'):
            return getattr(_arg0_cls, 'functionalBlock')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(A: Any, domain: Any = _UNSET) -> Any:
        A = linBlock._matlab_ctor(A, domain)
        return A

    def size(A: Any, dim: Any = _UNSET) -> Any:
        _nargout = ml.nargout()
        with ml.nargout_context(1):
            _nargin = len([_a for _a in (A, dim) if _a is not _UNSET])
            varargout = ml.ml_cell()
            m = ml.ml_horzcat(1, ml.Inf)
            if ml.ml_bool(ml.ml_gt(_nargin, 1)):
                varargout = ml.ml_cell((ml.ml_get(m, dim),))
            elif ml.ml_bool(ml.ml_le(_nargout, 1)):
                varargout = ml.ml_cell((m,))
            else:
                varargout = ml.ml_cell((ml.ml_get(m, 1), ml.ml_get(m, 2)))
            return ml.ml_unpack_varargout(varargout, _nargout)

    def uminus(A: Any) -> Any:
        if A is not _UNSET:
            A = ml.ml_copy(A)
        A = ml.ml_setfield(A, 'stack', (lambda A=A: (lambda z: ml.ml_neg(ml.ml_get(ml.ml_getfield(A, 'stack', False), z))))())
        return A

    def mtimes(A: Any, B: Any = _UNSET) -> Any:
        C = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.isnumeric(B)) and ml.ml_bool(ml.ml_eq(ml.length(B), 1)))):
            temp = A
            A = B
            B = temp
        if ml.ml_bool(ml.isa(B, 'chebfun')):
            C = ml.ml_dispatch('toFunction', A)
            C = ml.ml_get(C, B)
        elif ml.ml_bool(ml.isnumeric(A)):
            C = functionalBlock(ml.ml_getfield(B, 'domain'))
            C = ml.ml_setfield(C, 'stack', (lambda A=A, B=B: (lambda z: ml.ml_mtimes(A, ml.ml_get(ml.ml_getfield(B, 'stack', False), z))))())
            C = ml.ml_setfield(C, 'diffOrder', ml.ml_getfield(B, 'diffOrder'))
            C = ml.ml_setfield(C, 'iszero', (ml.ml_bool(ml.ml_eq(A, 0)) or ml.ml_bool(ml.ml_getfield(B, 'iszero'))))
            C = ml.ml_setfield(C, 'isNotDiffOrInt', ml.ml_getfield(B, 'isNotDiffOrInt'))
        elif ml.ml_bool(ml.isa(B, 'operatorBlock')):
            C = functionalBlock(ml.ml_getfield(A, 'domain'))
            C = ml.ml_setfield(C, 'stack', (lambda A=A, B=B: (lambda z: ml.ml_mtimes(ml.ml_get(ml.ml_getfield(A, 'stack', False), z), ml.ml_get(ml.ml_getfield(B, 'stack', False), z))))())
            C = ml.ml_setfield(C, 'diffOrder', ml.ml_add(ml.ml_getfield(A, 'diffOrder'), ml.ml_getfield(B, 'diffOrder')))
            C = ml.ml_setfield(C, 'iszero', (ml.ml_bool(ml.ml_getfield(A, 'iszero')) or ml.ml_bool(ml.ml_getfield(B, 'iszero'))))
            C = ml.ml_setfield(C, 'isNotDiffOrInt', (ml.ml_bool((ml.ml_bool(ml.ml_getfield(A, 'isNotDiffOrInt')) and ml.ml_bool(ml.ml_getfield(B, 'isNotDiffOrInt')))) or ml.ml_bool(ml.ml_getfield(C, 'iszero'))))
        else:
            ml.error('CHEBFUN:FUNCTIONALBLOCK:mtimes:badType', 'Unrecognized operand types.')
        return C

    def plus(A: Any, B: Any = _UNSET) -> Any:
        C = ml.ml_empty()
        if ml.ml_bool(ml.isa(A, 'operatorBlock')):
            C = ml.ml_add(A, ml.ml_dispatch('promote', B))
        elif ml.ml_bool(ml.isa(B, 'operatorBlock')):
            C = ml.ml_add(ml.ml_dispatch('promote', A), B)
        else:
            C = functionalBlock(ml.ml_getfield(A, 'domain'))
            C = ml.ml_setfield(C, 'stack', (lambda A=A, B=B: (lambda z: ml.ml_add(ml.ml_get(ml.ml_getfield(A, 'stack', False), z), ml.ml_get(ml.ml_getfield(B, 'stack', False), z))))())
            C = ml.ml_setfield(C, 'diffOrder', ml.max(ml.ml_getfield(A, 'diffOrder'), ml.ml_getfield(B, 'diffOrder')))
            C = ml.ml_setfield(C, 'iszero', (ml.ml_bool(ml.ml_getfield(A, 'iszero')) and ml.ml_bool(ml.ml_getfield(B, 'iszero'))))
            C = ml.ml_setfield(C, 'isNotDiffOrInt', (ml.ml_bool(ml.ml_getfield(A, 'isNotDiffOrInt')) and ml.ml_bool(ml.ml_getfield(B, 'isNotDiffOrInt'))))
        return C

    def promote(A: Any) -> Any:
        B = ml.ml_empty()
        def promoteStack(S: Any = _UNSET, z: Any = _UNSET) -> Any:
            Sz = ml.ml_empty()
            Sz = ml.ml_get(S, z)
            if ml.ml_bool(ml.isnumeric(Sz)):
                Sz = ml.repmat(Sz, ml.size(Sz, 2), 1)
            return Sz

        B = operatorBlock(ml.ml_getfield(A, 'domain'))
        B = ml.ml_setfield(B, 'stack', (lambda A=A: (lambda z: promoteStack(ml.ml_getfield(A, 'stack'), z)))())
        B = ml.ml_setfield(B, 'iszero', ml.ml_getfield(A, 'iszero'))
        B = ml.ml_setfield(B, 'diffOrder', 0)
        B = ml.ml_setfield(B, 'isNotDiffOrInt', ml.true)
        return B

    def iszero(A: Any) -> Any:
        out = ml.ml_empty()
        out = ml.ml_getfield(A, 'iszero')
        return out

    @staticmethod
    def dot(f: Any = _UNSET) -> Any:
        F = ml.ml_empty()
        F = ml.ml_dispatch('inner', f)
        return F

    @staticmethod
    def eval(*_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        E = ml.ml_empty()
        E = (lambda varargin=varargin: (lambda x: functionalBlock.feval(x, *(varargin[0] if varargin else ()))))()
        return E

    @staticmethod
    def jump(location: Any = _UNSET, dom: Any = _UNSET, order: Any = _UNSET) -> Any:
        J = ml.ml_empty()
        withBreak = ml.sort(ml.ml_horzcat(dom, location))
        dom = domain.merge(dom, withBreak)
        Er = functionalBlock.feval(location, dom, 1)
        El = functionalBlock.feval(location, dom, ml.ml_neg(1))
        J = ml.ml_mtimes(ml.ml_sub(Er, El), operatorBlock.diff(dom, order))
        J = ml.ml_setfield(J, 'isNotDiffOrInt', ml.ml_eq(order, 0))
        return J

    @staticmethod
    def jumpAt(domain: Any = _UNSET) -> Any:
        J = ml.ml_empty()
        J = (lambda domain=domain: (lambda loc, order: functionalBlock.jump(loc, domain, order)))()
        return J

    @staticmethod
    def feval(location: Any = _UNSET, *_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        E = ml.ml_empty()
        p = ml.inputParser()
        ml.addRequired(p, 'location')
        pref = cheboppref()
        ml.addOptional(p, 'domain', ml.ml_getfield(pref, 'domain'), ml.isnumeric)
        valid = (lambda x: (ml.ml_bool(ml.ischar(x)) or ml.ml_bool(ml.isnumeric(x))))
        ml.addOptional(p, 'direction', 0, valid)
        ml.parse(p, location, *(varargin[0] if varargin else ()))
        location = ml.ml_getfield(ml.ml_getfield(p, 'Results'), 'location')
        domain = ml.ml_getfield(ml.ml_getfield(p, 'Results'), 'domain')
        direction = ml.ml_getfield(ml.ml_getfield(p, 'Results'), 'direction')
        if ml.ml_bool(ml.ml_or(ml.ml_lt(location, ml.ml_get(domain, 1)), ml.ml_gt(location, ml.ml_get(domain, ml.ml_end(domain, 0, 1))))):
            ml.error('CHEBFUN:FUNCTIONALBLOCK:feval:badLocation', 'Evaluation location is not in the domain.')
        if ml.ml_bool(ml.ischar(direction)):
            if ml.ml_bool(ml.any(ml.strncmpi(direction, ml.ml_cell(('left', '-')), 1))):
                direction = ml.ml_neg(1)
            elif ml.ml_bool(ml.any(ml.strncmpi(direction, ml.ml_cell(('right', '+')), 1))):
                direction = ml.ml_pos(1)
            else:
                ml.error('CHEBFUN:FUNCTIONALBLOCK:feval:badDirection', ml.ml_horzcat("Direction must be 'left', 'right', ", "'+', or '-'."))
        E = functionalBlock(domain)
        E = ml.ml_setfield(E, 'stack', (lambda direction=direction, location=location: (lambda z: ml.feval(z, location, direction)))())
        E = ml.ml_setfield(E, 'isNotDiffOrInt', ml.true)
        return E

    @staticmethod
    def inner(f: Any = _UNSET, domain: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (f, domain) if _a is not _UNSET])
        F = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            F = functionalBlock(ml.ml_getfield(f, 'domain'))
        else:
            F = functionalBlock(domain)
        F = ml.ml_setfield(F, 'stack', (lambda f=f: (lambda z: ml.ml_dispatch('inner', z, f)))())
        F = ml.ml_setfield(F, 'diffOrder', 0)
        F = ml.ml_setfield(F, 'isNotDiffOrInt', ml.true)
        return F

    @staticmethod
    def sum(domain: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (domain,) if _a is not _UNSET])
        S = ml.ml_empty()
        pref = cheboppref()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            domain = ml.ml_getfield(pref, 'domain')
        S = functionalBlock(domain)
        S = ml.ml_setfield(S, 'stack', (lambda z: ml.sum(z)))
        S = ml.ml_setfield(S, 'diffOrder', ml.ml_neg(1))
        return S

    @staticmethod
    def zero(domain: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (domain,) if _a is not _UNSET])
        Z = ml.ml_empty()
        pref = cheboppref()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            domain = ml.ml_getfield(pref, 'domain')
        Z = functionalBlock(domain)
        Z = ml.ml_setfield(Z, 'stack', (lambda z: ml.ml_dispatch('zero', z)))
        Z = ml.ml_setfield(Z, 'diffOrder', 0)
        Z = ml.ml_setfield(Z, 'iszero', ml.true)
        Z = ml.ml_setfield(Z, 'isNotDiffOrInt', ml.true)
        return Z

# --- Bound standalone @ClassName/*.m methods ---

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return functionalBlock.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return functionalBlock.plus(other, self)
functionalBlock.__add__ = _dunder_add
functionalBlock.__radd__ = _dunder_radd
functionalBlock.__neg__ = lambda self: functionalBlock.uminus(self)
functionalBlock.__mul__ = lambda self, other: functionalBlock.mtimes(self, other)
functionalBlock.__rmul__ = lambda self, other: functionalBlock.mtimes(other, self)
functionalBlock.__matmul__ = lambda self, other: functionalBlock.mtimes(self, other)
functionalBlock.__call__ = lambda self, *args: functionalBlock.feval(self, *args)
