"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@operatorBlock/operatorBlock.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated.linBlock._class import linBlock as linBlock
from chebfun_target.translated._lazy import LazySymbol
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class operatorBlock(linBlock):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'operatorBlock'):
            return getattr(_arg0_cls, 'operatorBlock')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(A: Any, domain: Any = _UNSET) -> Any:
        A = linBlock._matlab_ctor(A, domain)
        return A

    def iszero(A: Any) -> Any:
        out = ml.ml_empty()
        out = ml.ml_getfield(A, 'iszero')
        return out

    def minus(A: Any, B: Any = _UNSET) -> Any:
        C = ml.ml_empty()
        C = ml.ml_add(A, ml.ml_neg(B))
        return C

    def mpower(A: Any, pow: Any = _UNSET) -> Any:
        B = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_ne(pow, ml.round(pow))) or ml.ml_bool(ml.ml_lt(pow, 0)))):
            ml.error('CHEBFUN:OPERATORBLOCK:mpower:badPower', 'Power must be a positive integer.')
        B = operatorBlock.eye(ml.ml_getfield(A, 'domain'))
        for i in ml.ml_iter(ml.ml_colon(1, pow)):
            B = ml.ml_mtimes(B, A)
        B = ml.ml_setfield(B, 'iszero', ml.ml_getfield(A, 'iszero'))
        B = ml.ml_setfield(B, 'isNotDiffOrInt', ml.ml_getfield(A, 'isNotDiffOrInt'))
        return B

    def mrdivide(A: Any, B: Any = _UNSET) -> Any:
        C = ml.ml_empty()
        if ml.ml_bool(ml.isnumeric(B)):
            C = ml.ml_mtimes(A, ml.ml_rdivide(1, B))
        else:
            ml.error('CHEBFUN:OPERATORBLOCK:mrdivide:unknown', '%s-%s division is not supported.', ml.class_(A), ml.class_(B))
        return C

    def mtimes(A: Any, B: Any = _UNSET) -> Any:
        C = ml.ml_empty()
        if ml.ml_bool(ml.isa(B, 'chebfun')):
            C = ml.ml_dispatch('toFunction', A)
            C = ml.ml_get(C, B)
        elif ml.ml_bool(ml.isnumeric(A)):
            isz = ml.ml_eq(A, 0)
            C = operatorBlock(ml.ml_getfield(B, 'domain'))
            C = ml.ml_setfield(C, 'stack', (lambda A=A, B=B: (lambda z: ml.ml_mtimes(A, ml.ml_get(ml.ml_getfield(B, 'stack', False), z))))())
            C = ml.ml_setfield(C, 'iszero', (ml.ml_bool(isz) or ml.ml_bool(ml.ml_getfield(B, 'iszero'))))
            C = ml.ml_setfield(C, 'isNotDiffOrInt', ml.ml_getfield(B, 'isNotDiffOrInt'))
            if ml.ml_bool(ml.ml_getfield(C, 'iszero')):
                C = ml.ml_setfield(C, 'diffOrder', 0)
            else:
                C = ml.ml_setfield(C, 'diffOrder', ml.ml_getfield(B, 'diffOrder'))
        elif ml.ml_bool(ml.isnumeric(B)):
            C = ml.ml_mtimes(B, A)
        elif ml.ml_bool(ml.isa(A, 'functionalBlock')):
            C = ml.ml_mtimes(ml.ml_dispatch('promote', A), B)
            return C
        elif ml.ml_bool(ml.isa(B, 'functionalBlock')):
            C = ml.ml_mtimes(A, ml.ml_dispatch('promote', B))
            return C
        else:
            C = operatorBlock(ml.ml_getfield(A, 'domain'))
            C = ml.ml_setfield(C, 'stack', (lambda A=A, B=B: (lambda z: ml.ml_mtimes(ml.ml_get(ml.ml_getfield(A, 'stack', False), z), ml.ml_get(ml.ml_getfield(B, 'stack', False), z))))())
            C = ml.ml_setfield(C, 'iszero', (ml.ml_bool(ml.ml_getfield(A, 'iszero')) or ml.ml_bool(ml.ml_getfield(B, 'iszero'))))
            C = ml.ml_setfield(C, 'isNotDiffOrInt', (ml.ml_bool((ml.ml_bool(ml.ml_getfield(A, 'isNotDiffOrInt')) and ml.ml_bool(ml.ml_getfield(B, 'isNotDiffOrInt')))) or ml.ml_bool(ml.ml_getfield(C, 'iszero'))))
            if ml.ml_bool(ml.ml_getfield(C, 'iszero')):
                C = ml.ml_setfield(C, 'diffOrder', 0)
            else:
                C = ml.ml_setfield(C, 'diffOrder', ml.ml_add(ml.ml_getfield(A, 'diffOrder'), ml.ml_getfield(B, 'diffOrder')))
        return C

    def plus(A: Any, B: Any = _UNSET) -> Any:
        C = ml.ml_empty()
        if ml.ml_bool(ml.isnumeric(A)):
            A = ml.ml_mtimes(A, operatorBlock.eye(ml.ml_getfield(B, 'domain')))
        elif ml.ml_bool(ml.isnumeric(B)):
            B = ml.ml_mtimes(B, operatorBlock.eye(ml.ml_getfield(A, 'domain')))
        if ml.ml_bool(ml.isa(A, 'functionalBlock')):
            A = ml.ml_dispatch('promote', A)
        elif ml.ml_bool(ml.isa(B, 'functionalBlock')):
            B = ml.ml_dispatch('promote', B)
        dom = domain.merge(ml.ml_getfield(A, 'domain'), ml.ml_getfield(B, 'domain'))
        C = operatorBlock(dom)
        C = ml.ml_setfield(C, 'stack', (lambda A=A, B=B: (lambda z: ml.ml_add(ml.ml_get(ml.ml_getfield(A, 'stack', False), z), ml.ml_get(ml.ml_getfield(B, 'stack', False), z))))())
        C = ml.ml_setfield(C, 'diffOrder', ml.max(ml.ml_getfield(A, 'diffOrder'), ml.ml_getfield(B, 'diffOrder')))
        C = ml.ml_setfield(C, 'iszero', (ml.ml_bool(ml.ml_getfield(A, 'iszero')) and ml.ml_bool(ml.ml_getfield(B, 'iszero'))))
        C = ml.ml_setfield(C, 'isNotDiffOrInt', (ml.ml_bool(ml.ml_getfield(A, 'isNotDiffOrInt')) and ml.ml_bool(ml.ml_getfield(B, 'isNotDiffOrInt'))))
        return C

    def size(A: Any, dim: Any = _UNSET) -> Any:
        _nargout = ml.nargout()
        with ml.nargout_context(1):
            _nargin = len([_a for _a in (A, dim) if _a is not _UNSET])
            varargout = ml.ml_cell()
            m = ml.ml_horzcat(ml.Inf, ml.Inf)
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

    @staticmethod
    def compose(g: Any = _UNSET, domain: Any = _UNSET) -> Any:
        C = ml.ml_empty()
        C = operatorBlock(domain)
        C = ml.ml_setfield(C, 'stack', (lambda g=g: (lambda z: ml.compose(z, g)))())
        C = ml.ml_setfield(C, 'isNotDiffOrInt', ml.true)
        return C

    @staticmethod
    def cumsum(*_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        C = ml.ml_empty()
        p = ml.inputParser()
        pref = cheboppref()
        ml.addOptional(p, 'domain', ml.ml_getfield(pref, 'domain'), ml.isnumeric)
        mcheck = (lambda m: ml.validateattributes(m, ml.ml_cell(('numeric',)), ml.ml_cell(('scalar', 'nonnegative', 'integer'))))
        ml.addOptional(p, 'm', 1, mcheck)
        ml.parse(p, *(varargin[0] if varargin else ()))
        dom = ml.ml_getfield(ml.ml_getfield(p, 'Results'), 'domain')
        m = ml.ml_getfield(ml.ml_getfield(p, 'Results'), 'm')
        C = operatorBlock(dom)
        C = ml.ml_setfield(C, 'stack', (lambda m=m: (lambda z: ml.cumsum(z, m)))())
        C = ml.ml_setfield(C, 'diffOrder', ml.ml_neg(m))
        return C

    @staticmethod
    def diff(*_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        D = ml.ml_empty()
        p = ml.inputParser()
        pref = cheboppref()
        ml.addOptional(p, 'domain', ml.ml_getfield(pref, 'domain'), ml.isnumeric)
        mcheck = (lambda m: ml.validateattributes(m, ml.ml_cell(('numeric',)), ml.ml_cell(('scalar', 'nonnegative', 'integer'))))
        ml.addOptional(p, 'm', 1, mcheck)
        ml.parse(p, *(varargin[0] if varargin else ()))
        dom = ml.ml_getfield(ml.ml_getfield(p, 'Results'), 'domain')
        m = ml.ml_getfield(ml.ml_getfield(p, 'Results'), 'm')
        D = operatorBlock(dom)
        D = ml.ml_setfield(D, 'stack', (lambda m=m: (lambda z: ml.diff(z, m)))())
        D = ml.ml_setfield(D, 'diffOrder', m)
        return D

    @staticmethod
    def eye(domain: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (domain,) if _a is not _UNSET])
        I = ml.ml_empty()
        pref = cheboppref()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            domain = ml.ml_getfield(pref, 'domain')
        I = operatorBlock(domain)
        I = ml.ml_setfield(I, 'stack', (lambda z: ml.eye(z)))
        I = ml.ml_setfield(I, 'diffOrder', 0)
        I = ml.ml_setfield(I, 'isNotDiffOrInt', ml.true)
        return I

    @staticmethod
    def fred(kernel: Any = _UNSET, domain: Any = _UNSET, *_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        F = ml.ml_empty()
        F = operatorBlock(domain)
        F = ml.ml_setfield(F, 'stack', (lambda kernel=kernel, varargin=varargin: (lambda z: ml.ml_dispatch('fred', kernel, z, *(varargin[0] if varargin else ()))))())
        F = ml.ml_setfield(F, 'diffOrder', ml.ml_neg(100))
        return F

    @staticmethod
    def mult(u: Any = _UNSET, dom: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (u, dom) if _a is not _UNSET])
        M = ml.ml_empty()
        if ml.ml_bool(ml.isnumeric(u)):
            M = ml.diag(u)
            return M
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            dom = ml.ml_getfield(u, 'domain')
        M = operatorBlock(dom)
        M = ml.ml_setfield(M, 'stack', (lambda u=u: (lambda z: ml.ml_dispatch('mult', z, u)))())
        M = ml.ml_setfield(M, 'diffOrder', 0)
        M = ml.ml_setfield(M, 'isNotDiffOrInt', ml.true)
        return M

    @staticmethod
    def outer(f: Any = _UNSET, g: Any = _UNSET, dom: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (f, g, dom) if _a is not _UNSET])
        M = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            fDom = ml.ml_getfield(f, 'domain')
            gDom = ml.ml_getfield(g, 'domain')
            ml.assert_((ml.ml_bool((ml.ml_bool(ml.ml_le(ml.length(fDom), 2)) and ml.ml_bool(ml.ml_le(ml.length(gDom), 2)))) and ml.ml_bool(ml.all(ml.ml_eq(fDom, gDom)))), 'CHEBFUN:OPERATORBLOCK:outer:domain', ml.ml_horzcat('The domains of the inputs must be the same, and not ', 'contain any breakpoints.'))
            dom = ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_colon(1, 2))
        M = operatorBlock(dom)
        M = ml.ml_setfield(M, 'stack', (lambda f=f, g=g: (lambda z: ml.ml_dispatch('outer', z, f, g)))())
        M = ml.ml_setfield(M, 'diffOrder', 0)
        M = ml.ml_setfield(M, 'isNotDiffOrInt', ml.true)
        return M

    @staticmethod
    def volt(kernel: Any = _UNSET, domain: Any = _UNSET, *_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        V = ml.ml_empty()
        V = operatorBlock(domain)
        V = ml.ml_setfield(V, 'stack', (lambda kernel=kernel, varargin=varargin: (lambda z: ml.ml_dispatch('volt', kernel, z, *(varargin[0] if varargin else ()))))())
        V = ml.ml_setfield(V, 'diffOrder', ml.ml_neg(1))
        return V

    @staticmethod
    def zeros(domain: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (domain,) if _a is not _UNSET])
        Z = ml.ml_empty()
        pref = cheboppref()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            domain = ml.ml_getfield(pref, 'domain')
        Z = operatorBlock(domain)
        Z = ml.ml_setfield(Z, 'stack', (lambda z: ml.zeros(z)))
        Z = ml.ml_setfield(Z, 'diffOrder', 0)
        Z = ml.ml_setfield(Z, 'iszero', ml.true)
        Z = ml.ml_setfield(Z, 'isNotDiffOrInt', ml.true)
        return Z

# --- Bound standalone @ClassName/*.m methods ---

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return operatorBlock.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return operatorBlock.plus(other, self)
operatorBlock.__add__ = _dunder_add
operatorBlock.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return operatorBlock.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return operatorBlock.minus(other, self)
operatorBlock.__sub__ = _dunder_sub
operatorBlock.__rsub__ = _dunder_rsub
operatorBlock.__neg__ = lambda self: operatorBlock.uminus(self)
operatorBlock.__mul__ = lambda self, other: operatorBlock.mtimes(self, other)
operatorBlock.__rmul__ = lambda self, other: operatorBlock.mtimes(other, self)
operatorBlock.__matmul__ = lambda self, other: operatorBlock.mtimes(self, other)
operatorBlock.__truediv__ = lambda self, other: operatorBlock.mrdivide(self, other)
operatorBlock.__pow__ = lambda self, other: operatorBlock.mpower(self, other)
operatorBlock.__rpow__ = lambda self, other: operatorBlock.mpower(other, self)
