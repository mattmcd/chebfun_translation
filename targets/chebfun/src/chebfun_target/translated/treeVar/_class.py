"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@treeVar/treeVar.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class treeVar(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.tree = ml.ml_empty()
        obj.domain = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'treeVar'):
            return getattr(_arg0_cls, 'treeVar')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(obj: Any, IDvec: Any = _UNSET, domain: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (IDvec, domain) if _a is not _UNSET])
        if ml.ml_bool(ml.ml_gt(_nargin, 0)):
            obj = ml.ml_setfield(obj, 'domain', domain)
        else:
            IDvec = 1
            obj = ml.ml_setfield(obj, 'domain', ml.ml_horzcat(ml.ml_neg(1), 1))
        obj = ml.ml_setfield(obj, 'tree', ml.struct('method', 'constr', 'numArgs', 0, 'diffOrder', ml.ml_mtimes(0, IDvec), 'height', 0, 'ID', ml.logical(IDvec), 'hasTerms', 0))
        return obj

    def abs(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'abs'))
        return f

    def acos(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'acos'))
        return f

    def acosd(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'acosd'))
        return f

    def acot(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'acot'))
        return f

    def acoth(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'acoth'))
        return f

    def acsc(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'acsc'))
        return f

    def acscd(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'acscd'))
        return f

    def acsch(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'acsch'))
        return f

    def airy(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'airy'))
        return f

    def asec(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'asec'))
        return f

    def asecd(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'asecd'))
        return f

    def asech(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'asech'))
        return f

    def asin(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'asin'))
        return f

    def asind(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'asind'))
        return f

    def asinh(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'asinh'))
        return f

    def atan(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'atan'))
        return f

    def atand(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'atand'))
        return f

    def atanh(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'atanh'))
        return f

    def compose(*_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        f = ml.ml_empty()
        ml.error('CHEBFUN:TREEVAR:COMPOSE:notSupported', ml.ml_horzcat('Compose is not supported in treeVar. Please specify ', 'conditions via N.BC rather than N.LBC/RBC.'))
        return f

    def conj(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'conj'))
        return f

    def cos(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'cos'))
        return f

    def cosd(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'cosd'))
        return f

    def cosh(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'cosh'))
        return f

    def cot(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'cot'))
        return f

    def cotd(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'cotd'))
        return f

    def coth(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'coth'))
        return f

    def csc(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'csc'))
        return f

    def cscd(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'cscd'))
        return f

    def csch(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'csch'))
        return f

    def cumsum(f: Any) -> Any:
        ml.error('CHEBFUN:TREEVAR:cumsum:notSupported', ml.ml_horzcat('First order ', 'reformulation does not support integral equations.\\nPlease ', 'specify conditions via N.BC rather than N.LBC/RBC.'))
        return f

    def diff(f: Any, k: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (f, k) if _a is not _UNSET])
        if f is not _UNSET:
            f = ml.ml_copy(f)
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            k = 1
        ml.assert_((ml.ml_bool(ml.strcmp(ml.ml_getfield(ml.ml_getfield(f, 'tree'), 'method'), 'constr')) and ml.ml_bool(ml.ml_eq(ml.ml_getfield(ml.ml_getfield(f, 'tree'), 'height'), 0))), 'CHEBFUN:TREEVAR:diff:diffArguments', ml.ml_horzcat('For first order formulation, the diff method does ', 'currently not support arguments other than simply the ', 'unknown functions. For example, diff(-u), diff(sin(u)) ', 'and diff(x*u) are unsupported. Please reformulate problem', ' or see "help cheboppref" for how to switch to global', ' methods'))
        f = ml.ml_setfield(f, 'tree', ml.struct('method', 'diff', 'numArgs', 2, 'left', ml.ml_getfield(f, 'tree'), 'right', k, 'diffOrder', ml.ml_add(ml.ml_getfield(ml.ml_getfield(f, 'tree'), 'diffOrder'), ml.ml_mtimes(k, ml.ml_getfield(ml.ml_getfield(f, 'tree'), 'ID'))), 'height', ml.ml_add(ml.ml_getfield(ml.ml_getfield(f, 'tree'), 'height'), 1), 'ID', ml.ml_getfield(ml.ml_getfield(f, 'tree'), 'ID'), 'hasTerms', ml.ml_getfield(ml.ml_getfield(f, 'tree'), 'hasTerms')))
        return f

    def disp(u: Any) -> Any:
        if ml.ml_bool(ml.ml_eq(ml.length(u), 1)):
            ml.disp('treeVar with tree:')
            ml.disp(ml.ml_getfield(u, 'tree'))
            ml.disp('and the domain:')
            ml.disp(ml.ml_getfield(u, 'domain'))
        else:
            ml.disp('Array-valued treeVar, with trees:')
            for treeCounter in ml.ml_iter(ml.ml_colon(1, ml.length(u))):
                ml.fprintf('tree %i\\n', treeCounter)
                ml.disp(ml.ml_getfield(ml.ml_get(u, treeCounter), 'tree'))
            ml.disp('and the domain:')
            ml.disp(ml.ml_getfield(ml.ml_get(u, 1), 'domain'))
        return None

    def exp(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'exp'))
        return f

    def expm1(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'expm1'))
        return f

    def feval(*_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        f = ml.ml_empty()
        ml.error('CHEBFUN:TREEVAR:FEVAL:notSupported', ml.ml_horzcat('Feval is not supported in treeVar. Please specify ', 'conditions via N.BC rather than N.LBC/RBC.'))
        return f

    def fred(*_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        f = ml.ml_empty()
        ml.error('CHEBFUN:TREEVAR:FRED:notSupported', ml.ml_horzcat('Fred is not supported in treeVar. Please specify ', 'conditions via N.BC rather than N.LBC/RBC.'))
        return f

    def imag(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'imag'))
        return f

    def log(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'log'))
        return f

    def log10(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'log10'))
        return f

    def log2(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'log2'))
        return f

    def log1p(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'log1p'))
        return f

    def minus(f: Any, g: Any = _UNSET) -> Any:
        h = ml.ml_empty()
        h = treeVar()
        if ml.ml_bool(ml.ml_not(ml.isa(f, 'treeVar'))):
            h = ml.ml_setfield(h, 'tree', treeVar.bivariate(f, ml.ml_getfield(g, 'tree'), 'minus', 1))
        elif ml.ml_bool(ml.ml_not(ml.isa(g, 'treeVar'))):
            h = ml.ml_setfield(h, 'tree', treeVar.bivariate(ml.ml_getfield(f, 'tree'), g, 'minus', 0))
        else:
            h = ml.ml_setfield(h, 'tree', treeVar.bivariate(ml.ml_getfield(f, 'tree'), ml.ml_getfield(g, 'tree'), 'minus', 2))
        h = ml.ml_setfield(h, 'domain', ml.ml_dispatch('updateDomain', f, g))
        return h

    def mrdivide(f: Any, g: Any = _UNSET) -> Any:
        h = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.isnumeric(f)) or ml.ml_bool(ml.isnumeric(g)))):
            h = ml.ml_rdivide(f, g)
            h = ml.ml_setfield(h, 'domain', ml.ml_dispatch('updateDomain', f, g))
        else:
            ml.error('Dimension mismatch')
        return h

    def mtimes(f: Any, g: Any = _UNSET) -> Any:
        h = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.isnumeric(f)) or ml.ml_bool(ml.isnumeric(g)))):
            h = ml.ml_times(f, g)
            h = ml.ml_setfield(h, 'domain', ml.ml_dispatch('updateDomain', f, g))
        else:
            ml.error('Dimension mismatch')
        return h

    def pow2(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'pow2'))
        return f

    def power(f: Any, g: Any = _UNSET) -> Any:
        h = ml.ml_empty()
        h = treeVar()
        if ml.ml_bool(ml.ml_not(ml.isa(f, 'treeVar'))):
            h = ml.ml_setfield(h, 'tree', treeVar.bivariate(f, ml.ml_getfield(g, 'tree'), 'power', 1))
        elif ml.ml_bool(ml.ml_not(ml.isa(g, 'treeVar'))):
            h = ml.ml_setfield(h, 'tree', treeVar.bivariate(ml.ml_getfield(f, 'tree'), g, 'power', 0))
        else:
            h = ml.ml_setfield(h, 'tree', treeVar.bivariate(ml.ml_getfield(f, 'tree'), ml.ml_getfield(g, 'tree'), 'power', 2))
        h = ml.ml_setfield(h, 'domain', ml.ml_dispatch('updateDomain', f, g))
        return h

    def plot(treeVar: Any, *_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        treeVar.plotTree(ml.ml_getfield(treeVar, 'tree'), *(varargin[0] if varargin else ()))
        return None

    def plus(f: Any, g: Any = _UNSET) -> Any:
        h = ml.ml_empty()
        h = treeVar()
        if ml.ml_bool(ml.ml_not(ml.isa(f, 'treeVar'))):
            h = ml.ml_setfield(h, 'tree', treeVar.bivariate(f, ml.ml_getfield(g, 'tree'), 'plus', 1))
        elif ml.ml_bool(ml.ml_not(ml.isa(g, 'treeVar'))):
            h = ml.ml_setfield(h, 'tree', treeVar.bivariate(ml.ml_getfield(f, 'tree'), g, 'plus', 0))
        else:
            h = ml.ml_setfield(h, 'tree', treeVar.bivariate(ml.ml_getfield(f, 'tree'), ml.ml_getfield(g, 'tree'), 'plus', 2))
        h = ml.ml_setfield(h, 'domain', ml.ml_dispatch('updateDomain', f, g))
        return h

    def print(treeVar: Any, *_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        s = ml.ml_empty()
        s = treeVar.printTree(ml.ml_getfield(treeVar, 'tree'), *(varargin[0] if varargin else ()))
        return s

    def rdivide(f: Any, g: Any = _UNSET) -> Any:
        h = ml.ml_empty()
        h = treeVar()
        if ml.ml_bool(ml.ml_not(ml.isa(f, 'treeVar'))):
            h = ml.ml_setfield(h, 'tree', treeVar.bivariate(f, ml.ml_getfield(g, 'tree'), 'rdivide', 1))
        elif ml.ml_bool(ml.ml_not(ml.isa(g, 'treeVar'))):
            h = ml.ml_setfield(h, 'tree', treeVar.bivariate(ml.ml_getfield(f, 'tree'), g, 'rdivide', 0))
        else:
            h = ml.ml_setfield(h, 'tree', treeVar.bivariate(ml.ml_getfield(f, 'tree'), ml.ml_getfield(g, 'tree'), 'rdivide', 2))
        h = ml.ml_setfield(h, 'domain', ml.ml_dispatch('updateDomain', f, g))
        return h

    def real(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'real'))
        return f

    def sec(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'sec'))
        return f

    def secd(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'secd'))
        return f

    def sech(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'sech'))
        return f

    def sin(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'sin'))
        return f

    def sind(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'sind'))
        return f

    def sinh(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'sinh'))
        return f

    def sqrt(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'sqrt'))
        return f

    def subsref(t: Any, index: Any = _UNSET) -> Any:
        out = ml.ml_empty()
        if ml.ml_bool(ml.strcmp(ml.ml_getfield(ml.ml_get(index, 1), 'type'), '.')):
            out = ml.builtin('subsref', t, index)
        else:
            ml.error('CHEBFUN:TREEVAR:SUBSREF:notSupported', 't() is not supported in treeVar.')
        return out

    def sum(f: Any) -> Any:
        ml.error('CHEBFUN:TREEVAR:cumsum:notSupported', ml.ml_horzcat('First order ', 'reformulation does not support integral equations.\\nPlease ', 'specify conditions via N.BC rather than N.LBC/RBC.'))
        return f

    def tan(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'tan'))
        return f

    def tand(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'tand'))
        return f

    def tanh(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'tanh'))
        return f

    def times(f: Any, g: Any = _UNSET) -> Any:
        h = ml.ml_empty()
        h = treeVar()
        if ml.ml_bool(ml.ml_not(ml.isa(f, 'treeVar'))):
            h = ml.ml_setfield(h, 'tree', treeVar.bivariate(f, ml.ml_getfield(g, 'tree'), 'times', 1))
        elif ml.ml_bool(ml.ml_not(ml.isa(g, 'treeVar'))):
            h = ml.ml_setfield(h, 'tree', treeVar.bivariate(ml.ml_getfield(f, 'tree'), g, 'times', 0))
        else:
            h = ml.ml_setfield(h, 'tree', treeVar.bivariate(ml.ml_getfield(f, 'tree'), ml.ml_getfield(g, 'tree'), 'times', 2))
        h = ml.ml_setfield(h, 'domain', ml.ml_dispatch('updateDomain', f, g))
        return h

    def uminus(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'uminus'))
        return f

    def uplus(f: Any) -> Any:
        if f is not _UNSET:
            f = ml.ml_copy(f)
        f = ml.ml_setfield(f, 'tree', f.univariate(ml.ml_getfield(f, 'tree'), 'uplus'))
        return f

    def volt(*_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        f = ml.ml_empty()
        ml.error('CHEBFUN:TREEVAR:VOLT:notSupported', ml.ml_horzcat('Volt is not supported in treeVar. Please specify ', 'conditions via N.BC rather than N.LBC/RBC.'))
        return f

    def updateDomain(f: Any, g: Any = _UNSET) -> Any:
        dom = ml.ml_empty()
        if ml.ml_bool(ml.isnumeric(f)):
            dom = ml.ml_getfield(g, 'domain')
        elif ml.ml_bool(ml.isnumeric(g)):
            dom = ml.ml_getfield(f, 'domain')
        else:
            dom = ml.union(ml.ml_getfield(f, 'domain'), ml.ml_getfield(g, 'domain'))
        return dom

# --- Bound standalone @ClassName/*.m methods ---
from . import bivariate as _m_bivariate
treeVar.bivariate = staticmethod(_m_bivariate.bivariate)
from . import expandTree as _m_expandTree
treeVar.expandTree = staticmethod(_m_expandTree.expandTree)
from . import printTree as _m_printTree
treeVar.printTree = staticmethod(_m_printTree.printTree)
from . import sortConditions as _m_sortConditions
treeVar.sortConditions = staticmethod(_m_sortConditions.sortConditions)
from . import splitTree as _m_splitTree
treeVar.splitTree = staticmethod(_m_splitTree.splitTree)
from . import toAnon as _m_toAnon
treeVar.toAnon = staticmethod(_m_toAnon.toAnon)
from . import toFirstOrder as _m_toFirstOrder
treeVar.toFirstOrder = staticmethod(_m_toFirstOrder.toFirstOrder)
from . import toRHS as _m_toRHS
treeVar.toRHS = staticmethod(_m_toRHS.toRHS)
from . import tree2infix as _m_tree2infix
treeVar.tree2infix = staticmethod(_m_tree2infix.tree2infix)
from . import univariate as _m_univariate
treeVar.univariate = staticmethod(_m_univariate.univariate)

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return treeVar.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return treeVar.plus(other, self)
treeVar.__add__ = _dunder_add
treeVar.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return treeVar.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return treeVar.minus(other, self)
treeVar.__sub__ = _dunder_sub
treeVar.__rsub__ = _dunder_rsub
treeVar.__neg__ = lambda self: treeVar.uminus(self)
treeVar.__pos__ = lambda self: treeVar.uplus(self)
def _dunder_mul(self: Any, other: Any) -> Any:
    if isinstance(other, treeVar):
        return treeVar.times(self, other)
    return treeVar.mtimes(self, other)
def _dunder_rmul(self: Any, other: Any) -> Any:
    return treeVar.mtimes(other, self)
treeVar.__mul__ = _dunder_mul
treeVar.__rmul__ = _dunder_rmul
treeVar.__matmul__ = lambda self, other: treeVar.mtimes(self, other)
def _dunder_truediv(self: Any, other: Any) -> Any:
    if isinstance(other, treeVar):
        return treeVar.rdivide(self, other)
    return treeVar.mrdivide(self, other)
def _dunder_rtruediv(self: Any, other: Any) -> Any:
    return treeVar.rdivide(other, self)
treeVar.__truediv__ = _dunder_truediv
treeVar.__rtruediv__ = _dunder_rtruediv
treeVar.__pow__ = lambda self, other: treeVar.power(self, other)
treeVar.__rpow__ = lambda self, other: treeVar.power(other, self)
treeVar.__call__ = lambda self, *args: treeVar.feval(self, *args)
