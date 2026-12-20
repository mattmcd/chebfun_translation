"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebmatrix/chebmatrix.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class chebmatrix(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.blocks = ml.ml_cell()
        obj.domain = ml.ml_empty()
        obj.diffOrder = ml.ml_empty()
        obj.isNotDiffOrInt = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'chebmatrix'):
            return getattr(_arg0_cls, 'chebmatrix')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(A: Any, data: Any = _UNSET, dom: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (data, dom) if _a is not _UNSET])
        data = parseData(data)
        if ml.ml_bool(ml.isempty(data)):
            return A
        elif ml.ml_bool(ml.iscell(data)):
            A = ml.ml_setfield(A, 'blocks', data)
            A = ml.ml_setfield(A, 'domain', A.mergeDomains(*ml.ml_cell_expand(data)))
        elif ml.ml_bool(ml.isa(data, 'chebmatrix')):
            A = ml.ml_setfield(A, 'blocks', ml.ml_getfield(data, 'blocks'))
            A = ml.ml_setfield(A, 'domain', ml.ml_getfield(data, 'domain'))
        else:
            A = ml.ml_setfield(A, 'blocks', ml.ml_cell((data,)))
            try:
                A = ml.ml_setfield(A, 'domain', ml.ml_getfield(data, 'domain'))
            except Exception:
                pass
        if ml.ml_bool(ml.ml_gt(_nargin, 1)):
            A = ml.ml_setfield(A, 'domain', A.mergeDomains(ml.ml_getfield(A, 'domain'), dom))
        return A

    def get_diffOrder(L: Any) -> Any:
        d = ml.ml_empty()
        d = ml.ml_dispatch('getDiffOrder', L)
        return d

    def getDiffOrder(A: Any) -> Any:
        d = ml.ml_empty()
        d = ml.zeros(ml.size(A))
        for j in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(A, 'blocks')))):
            if ml.ml_bool(ml.isa(ml.ml_cell_get(ml.ml_getfield(A, 'blocks', False), j), 'operatorBlock')):
                d = ml.ml_set(d, ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(A, 'blocks', False), j), 'diffOrder'), j)
        return d

    def get_isNotDiffOrInt(L: Any) -> Any:
        d = ml.ml_empty()
        d = ml.ml_dispatch('getIsNotDiffOrInt', L)
        return d

    def getIsNotDiffOrInt(A: Any) -> Any:
        d = ml.ml_empty()
        d = ml.zeros(ml.size(A))
        for j in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(A, 'blocks')))):
            if ml.ml_bool(ml.isa(ml.ml_cell_get(ml.ml_getfield(A, 'blocks', False), j), 'operatorBlock')):
                d = ml.ml_set(d, ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(A, 'blocks', False), j), 'isNotDiffOrInt'), j)
        return d

    def end(A: Any, k: Any = _UNSET, n: Any = _UNSET) -> Any:
        e = ml.ml_empty()
        if ml.ml_bool(ml.ml_gt(n, 2)):
            ml.error('CHEBFUN:CHEBMATRIX:end:ngt2', 'Index exceeds CHEBMATRIX dimensions.')
        s = ml.size(ml.ml_getfield(A, 'blocks'))
        if ml.ml_bool(ml.ml_eq(n, 1)):
            e = ml.prod(s)
        else:
            e = ml.ml_get(s, k)
        return e

    def isFunVariable(A: Any, k: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (A, k) if _a is not _UNSET])
        out = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'blockSizes', A)
        rowSize = _out_0
        colSize = _out_1
        out = ml.isinf(ml.ml_get(colSize, 1, ml.ML_COLON))
        if ml.ml_bool(ml.ml_gt(_nargin, 1)):
            out = ml.ml_get(out, k)
        return out

    def ctranspose(A: Any) -> Any:
        if A is not _UNSET:
            A = ml.ml_copy(A)
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(A, 'blocks')))):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(A, 'blocks'), ml.ml_ctranspose(ml.ml_cell_get(ml.ml_getfield(A, 'blocks', False), k)), k)
            A = ml.ml_setfield(A, 'blocks', _nested_tmp)
        A = ml.ml_setfield(A, 'blocks', ml.ml_transpose(ml.ml_getfield(A, 'blocks')))
        return A

    def length(A: Any) -> Any:
        l = ml.ml_empty()
        l = ml.max(ml.size(A))
        return l

    def loglog(A: Any, *_varargin: Any) -> Any:
        _nargout = ml.nargout()
        with ml.nargout_context(1):
            varargin = [list(_varargin)] if _varargin else []
            varargout = ml.ml_cell()
            h = ml.ml_empty()
            xData = ml.ml_empty()
            yData = ml.ml_empty()
            s = ml.cellfun((lambda b: ml.min(ml.size(b))), ml.ml_getfield(A, 'blocks'))
            if ml.ml_bool(ml.ml_not(ml.all(ml.isfinite(ml.ml_get(s, ml.ML_COLON))))):
                ml.error('CHEBFUN:CHEBMATRIX:loglog:infBlock', 'LOGLOG plot of infinite blocks is not supported.')
            _cell_idx = ml.ml_colon(1, 3)
            h = ml.ml_cell_set(h, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.plot, A, *(varargin[0] if varargin else ())), _cell_idx)
            for j in ml.ml_iter(ml.ml_colon(1, 3)):
                for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_cell_get(h, j)))):
                    xData = ml.get(ml.ml_get(ml.ml_cell_get(h, j), k), 'xData')
                    xData = ml.ml_set(xData, 0, ml.ml_lt(xData, 0))
                    ml.set(ml.ml_get(ml.ml_cell_get(h, j), k), 'yData', xData)
                    yData = ml.get(ml.ml_get(ml.ml_cell_get(h, j), k), 'yData')
                    yData = ml.ml_set(yData, 0, ml.ml_lt(yData, 0))
                    ml.set(ml.ml_get(ml.ml_cell_get(h, j), k), 'yData', yData)
            ml.set(gca, 'XScale', 'log', 'YScale', 'log')
            if ml.ml_bool(ml.ml_gt(_nargout, 0)):
                varargout = h
            return ml.ml_unpack_varargout(varargout, _nargout)

    def num2cell(A: Any) -> Any:
        out = ml.ml_empty()
        out = ml.ml_getfield(A, 'blocks')
        return out

    def semilogx(A: Any, *_varargin: Any) -> Any:
        _nargout = ml.nargout()
        with ml.nargout_context(1):
            varargin = [list(_varargin)] if _varargin else []
            varargout = ml.ml_cell()
            h = ml.ml_empty()
            xData = ml.ml_empty()
            s = ml.cellfun((lambda b: ml.min(ml.size(b))), ml.ml_getfield(A, 'blocks'))
            if ml.ml_bool(ml.ml_not(ml.all(ml.isfinite(ml.ml_get(s, ml.ML_COLON))))):
                ml.error('CHEBFUN:CHEBMATRIX:semilogx:infBlock', 'SEMILOGX plot of infinite blocks is not supported.')
            _cell_idx = ml.ml_colon(1, 3)
            h = ml.ml_cell_set(h, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.plot, A, *(varargin[0] if varargin else ())), _cell_idx)
            for j in ml.ml_iter(ml.ml_colon(1, 3)):
                for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_cell_get(h, j)))):
                    xData = ml.get(ml.ml_get(ml.ml_cell_get(h, j), k), 'xData')
                    xData = ml.ml_set(xData, 0, ml.ml_lt(xData, 0))
                    ml.set(ml.ml_get(ml.ml_cell_get(h, j), k), 'xData', xData)
            ml.set(gca, 'XScale', 'log')
            if ml.ml_bool(ml.ml_gt(_nargout, 0)):
                varargout = h
            return ml.ml_unpack_varargout(varargout, _nargout)

    def semilogy(A: Any, *_varargin: Any) -> Any:
        _nargout = ml.nargout()
        with ml.nargout_context(1):
            varargin = [list(_varargin)] if _varargin else []
            varargout = ml.ml_cell()
            h = ml.ml_empty()
            yData = ml.ml_empty()
            s = ml.cellfun((lambda b: ml.min(ml.size(b))), ml.ml_getfield(A, 'blocks'))
            if ml.ml_bool(ml.ml_not(ml.all(ml.isfinite(ml.ml_get(s, ml.ML_COLON))))):
                ml.error('CHEBFUN:CHEBMATRIX:semilogy:infBlock', 'SEMILOGY plot of infinite blocks is not supported.')
            _cell_idx = ml.ml_colon(1, 3)
            h = ml.ml_cell_set(h, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.plot, A, *(varargin[0] if varargin else ())), _cell_idx)
            for j in ml.ml_iter(ml.ml_colon(1, 3)):
                for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_cell_get(h, j)))):
                    yData = ml.get(ml.ml_get(ml.ml_cell_get(h, j), k), 'yData')
                    yData = ml.ml_set(yData, 0, ml.ml_lt(yData, 0))
                    ml.set(ml.ml_get(ml.ml_cell_get(h, j), k), 'yData', yData)
            ml.set(gca, 'YScale', 'log')
            if ml.ml_bool(ml.ml_gt(_nargout, 0)):
                varargout = h
            return ml.ml_unpack_varargout(varargout, _nargout)

    def simplify(A: Any, *_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        if A is not _UNSET:
            A = ml.ml_copy(A)
        isCheb = ml.cellfun((lambda v: ml.isa(v, 'chebfun')), ml.ml_getfield(A, 'blocks'))
        _nested_tmp = ml.ml_set(ml.ml_getfield_or_empty(A, 'blocks'), ml.cellfun((lambda varargin=varargin: (lambda v: ml.ml_dispatch('simplify', v, *(varargin[0] if varargin else ()))))(), ml.ml_get(ml.ml_getfield(A, 'blocks', False), isCheb), 'UniformOutput', ml.false), isCheb)
        A = ml.ml_setfield(A, 'blocks', _nested_tmp)
        return A

    def transpose(A: Any) -> Any:
        if A is not _UNSET:
            A = ml.ml_copy(A)
        A = ml.ml_setfield(A, 'blocks', ml.ml_ctranspose(ml.ml_getfield(A, 'blocks')))
        return A

    def vscale(A: Any) -> Any:
        out = ml.ml_empty()
        isDoub = ml.cellfun((lambda v: ml.isfinite(ml.max(ml.size(v)))), ml.ml_getfield(A, 'blocks'))
        isCheb = ml.ml_and(ml.cellfun((lambda v: ml.isfinite(ml.min(ml.size(v)))), ml.ml_getfield(A, 'blocks')), ml.ml_not(isDoub))
        out = ml.ml_nan(ml.size(ml.ml_getfield(A, 'blocks')))
        out = ml.ml_set(out, ml.cellfun((lambda v: ml.abs(v)), ml.ml_get(ml.ml_getfield(A, 'blocks', False), isDoub)), isDoub)
        out = ml.ml_set(out, ml.cellfun((lambda v: ml.ml_dispatch('vscale', v)), ml.ml_get(ml.ml_getfield(A, 'blocks', False), isCheb)), isCheb)
        return out

    def cellfun(op: Any, A: Any = _UNSET, *_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        if A is not _UNSET:
            A = ml.ml_copy(A)
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        uniOut = ml.false
        for k in ml.ml_iter(ml.ml_colon(ml.ml_sub(ml.numel(varargin), 1), 1, ml.ml_neg(1))):
            if ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, k), 'UniformOutput')):
                uniOut = ml.ml_cell_get(varargin, ml.ml_add(k, 1))
                varargin = ml.ml_set(varargin, ml.ml_empty(), ml.ml_colon(k, ml.ml_add(k, 1)))
                break
        varargin = ml.cellfun((lambda v: ml.ml_getfield(v, 'blocks')), varargin, 'UniformOutput', ml.false)
        if ml.ml_bool(ml.ml_not(uniOut)):
            A = ml.ml_setfield(A, 'blocks', ml.cellfun(op, ml.ml_getfield(A, 'blocks'), *(varargin[0] if varargin else ()), 'UniformOutput', ml.false))
        else:
            A = ml.cellfun(op, ml.ml_getfield(A, 'blocks'), *(varargin[0] if varargin else ()), 'UniformOutput', ml.true)
        return A

    def abs(A: Any) -> Any:
        A = ml.cellfun(ml.abs, A)
        return A

    def acos(A: Any) -> Any:
        A = ml.cellfun(ml.acos, A)
        return A

    def acosd(A: Any) -> Any:
        A = ml.cellfun(ml.acosd, A)
        return A

    def acosh(A: Any) -> Any:
        A = ml.cellfun(ml.acosh, A)
        return A

    def acot(A: Any) -> Any:
        A = ml.cellfun(ml.acot, A)
        return A

    def acotd(A: Any) -> Any:
        A = ml.cellfun(ml.acotd, A)
        return A

    def acoth(A: Any) -> Any:
        A = ml.cellfun(ml.acoth, A)
        return A

    def acsc(A: Any) -> Any:
        A = ml.cellfun(ml.acsc, A)
        return A

    def acscd(A: Any) -> Any:
        A = ml.cellfun(ml.acscd, A)
        return A

    def acsch(A: Any) -> Any:
        A = ml.cellfun(ml.acsch, A)
        return A

    def asec(A: Any) -> Any:
        A = ml.cellfun(ml.asec, A)
        return A

    def asecd(A: Any) -> Any:
        A = ml.cellfun(ml.asecd, A)
        return A

    def asech(A: Any) -> Any:
        A = ml.cellfun(ml.asech, A)
        return A

    def asin(A: Any) -> Any:
        A = ml.cellfun(ml.asin, A)
        return A

    def asind(A: Any) -> Any:
        A = ml.cellfun(ml.asind, A)
        return A

    def asinh(A: Any) -> Any:
        A = ml.cellfun(ml.asinh, A)
        return A

    def atan(A: Any) -> Any:
        A = ml.cellfun(ml.atan, A)
        return A

    def atand(A: Any) -> Any:
        A = ml.cellfun(ml.atand, A)
        return A

    def atanh(A: Any) -> Any:
        A = ml.cellfun(ml.atanh, A)
        return A

    def cos(A: Any) -> Any:
        A = ml.cellfun(ml.cos, A)
        return A

    def cosd(A: Any) -> Any:
        A = ml.cellfun(ml.cosd, A)
        return A

    def cosh(A: Any) -> Any:
        A = ml.cellfun(ml.cosh, A)
        return A

    def cot(A: Any) -> Any:
        A = ml.cellfun(ml.cot, A)
        return A

    def cotd(A: Any) -> Any:
        A = ml.cellfun(ml.cotd, A)
        return A

    def coth(A: Any) -> Any:
        A = ml.cellfun(ml.coth, A)
        return A

    def csc(A: Any) -> Any:
        A = ml.cellfun(ml.csc, A)
        return A

    def cscd(A: Any) -> Any:
        A = ml.cellfun(ml.cscd, A)
        return A

    def csch(A: Any) -> Any:
        A = ml.cellfun(ml.csch, A)
        return A

    def diff(A: Any, *_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        A = ml.cellfun((lambda varargin=varargin: (lambda A: ml.diff(A, *(varargin[0] if varargin else ()))))(), A)
        return A

    def double(A: Any) -> Any:
        A = ml.cellfun(ml.double, A, 'UniformOutput', ml.true)
        return A

    def erf(A: Any) -> Any:
        A = ml.cellfun(ml.erf, A)
        return A

    def erfc(A: Any) -> Any:
        A = ml.cellfun(ml.erfc, A)
        return A

    def erfcinv(A: Any) -> Any:
        A = ml.cellfun(ml.erfcinv, A)
        return A

    def erfcx(A: Any) -> Any:
        A = ml.cellfun(ml.erfcx, A)
        return A

    def erfinv(A: Any) -> Any:
        A = ml.cellfun(ml.erfinv, A)
        return A

    def exp(A: Any) -> Any:
        A = ml.cellfun(ml.exp, A)
        return A

    def expm1(A: Any) -> Any:
        A = ml.cellfun(ml.expm1, A)
        return A

    def feval(A: Any, *_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        A = ml.cellfun((lambda varargin=varargin: (lambda a: ml.feval(a, *(varargin[0] if varargin else ()))))(), A, 'UniformOutput', ml.true)
        return A

    def fix(A: Any) -> Any:
        A = ml.cellfun(ml.fix, A)
        return A

    def floor(A: Any) -> Any:
        A = ml.cellfun(ml.floor, A)
        return A

    def heaviside(A: Any) -> Any:
        A = ml.cellfun((lambda *_a: ml.ml_dispatch('heaviside', *_a)), A)
        return A

    def integral(A: Any) -> Any:
        A = ml.cellfun((lambda *_a: ml.ml_dispatch('integral', *_a)), A, 'UniformOutput', ml.true)
        return A

    def imag(A: Any) -> Any:
        A = ml.cellfun(ml.imag, A)
        return A

    def log(A: Any) -> Any:
        A = ml.cellfun(ml.log, A)
        return A

    def log10(A: Any) -> Any:
        A = ml.cellfun(ml.log10, A)
        return A

    def log1p(A: Any) -> Any:
        A = ml.cellfun(ml.log1p, A)
        return A

    def log2(A: Any) -> Any:
        A = ml.cellfun(ml.log2, A)
        return A

    def max(A: Any) -> Any:
        A = ml.cellfun(ml.max, A, 'UniformOutput', ml.true)
        return A

    def min(A: Any) -> Any:
        A = ml.cellfun(ml.min, A, 'UniformOutput', ml.true)
        return A

    def mrdivide(A: Any, b: Any = _UNSET) -> Any:
        if ml.ml_bool((ml.ml_bool(ml.isnumeric(b)) and ml.ml_bool(ml.isscalar(b)))):
            A = ml.cellfun((lambda b=b: (lambda A: ml.ml_mrdivide(A, b)))(), A)
        else:
            ml.error('CHEBFUN:CHEBMATRIX:mrdivide:notScalar', 'CHEBMATRIX/MRDIVIDE only supports division by scalars.')
        return A

    def power(A: Any, b: Any = _UNSET) -> Any:
        if ml.ml_bool(ml.isnumeric(b)):
            A = ml.cellfun((lambda b=b: (lambda A: ml.ml_power(A, b)))(), A)
        elif ml.ml_bool(ml.isnumeric(A)):
            A = ml.cellfun((lambda A=A: (lambda b: ml.ml_power(A, b)))(), b)
        else:
            A = ml.cellfun(ml.ml_power, A, b)
        return A

    def real(A: Any) -> Any:
        A = ml.cellfun(ml.real, A)
        return A

    def reallog(A: Any) -> Any:
        A = ml.cellfun(ml.reallog, A)
        return A

    def rdivide(A: Any, b: Any = _UNSET) -> Any:
        if A is not _UNSET:
            A = ml.ml_copy(A)
        if ml.ml_bool(ml.isnumeric(b)):
            if ml.ml_bool(ml.isscalar(b)):
                A = ml.cellfun((lambda b=b: (lambda A: ml.ml_rdivide(A, b)))(), A)
            else:
                if ml.ml_bool(ml.ml_not(ml.all(ml.ml_eq(ml.size(ml.ml_getfield(A, 'blocks')), ml.size(b))))):
                    ml.error('CHEBFUN:CHEBMATRIX:rdivide:dimensions', 'Matrix dimensions must agree.')
                for k in ml.ml_iter(ml.ml_colon(1, ml.numel(b))):
                    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(A, 'blocks'), ml.ml_mrdivide(ml.ml_cell_get(ml.ml_getfield(A, 'blocks', False), k), ml.ml_get(b, k)), k)
                    A = ml.ml_setfield(A, 'blocks', _nested_tmp)
        elif ml.ml_bool(ml.isnumeric(A)):
            A = ml.cellfun((lambda A=A: (lambda b: ml.ml_rdivide(A, b)))(), b)
        else:
            A = ml.cellfun(ml.ml_rdivide, A, b)
        return A

    def round(A: Any) -> Any:
        A = ml.cellfun(ml.round, A)
        return A

    def sec(A: Any) -> Any:
        A = ml.cellfun(ml.sec, A)
        return A

    def secd(A: Any) -> Any:
        A = ml.cellfun(ml.secd, A)
        return A

    def sech(A: Any) -> Any:
        A = ml.cellfun(ml.sech, A)
        return A

    def sign(A: Any) -> Any:
        A = ml.cellfun(ml.sign, A)
        return A

    def sin(A: Any) -> Any:
        A = ml.cellfun(ml.sin, A)
        return A

    def sinc(A: Any) -> Any:
        A = ml.cellfun((lambda *_a: ml.ml_dispatch('sinc', *_a)), A)
        return A

    def sind(A: Any) -> Any:
        A = ml.cellfun(ml.sind, A)
        return A

    def sinh(A: Any) -> Any:
        A = ml.cellfun(ml.sinh, A)
        return A

    def sqrt(A: Any) -> Any:
        A = ml.cellfun(ml.sqrt, A)
        return A

    def sum(A: Any) -> Any:
        A = ml.cellfun(ml.sum, A, 'UniformOutput', ml.true)
        return A

    def tan(A: Any) -> Any:
        A = ml.cellfun(ml.tan, A)
        return A

    def tand(A: Any) -> Any:
        A = ml.cellfun(ml.tand, A)
        return A

    def tanh(A: Any) -> Any:
        A = ml.cellfun(ml.tanh, A)
        return A

    def times(A: Any, b: Any = _UNSET) -> Any:
        if ml.ml_bool(ml.ml_not(ml.isscalar(b))):
            b = chebmatrix(b)
        if ml.ml_bool(ml.ml_not(ml.isscalar(A))):
            A = chebmatrix(A)
        if ml.ml_bool(ml.isnumeric(b)):
            A = ml.cellfun((lambda b=b: (lambda A: ml.ml_times(A, b)))(), A)
        elif ml.ml_bool(ml.isnumeric(A)):
            A = ml.cellfun((lambda A=A: (lambda b: ml.ml_times(A, b)))(), b)
        else:
            A = ml.cellfun(ml.ml_times, A, b)
        return A

    def uminus(A: Any) -> Any:
        A = ml.cellfun(ml.ml_neg, A)
        return A

    def uplus(A: Any) -> Any:
        return A


def parseData(data: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.isa(data, 'chebmatrix')):
        pass
    elif ml.ml_bool(ml.ml_not(ml.iscell(data))):
        if ml.ml_bool((ml.ml_bool(ml.isnumeric(data)) or ml.ml_bool(ml.isa(data, 'chebfun')))):
            data = ml.num2cell(data)
    elif ml.ml_bool(ml.ml_not(ml.all(ml.ml_eq(ml.cellfun(ml.numel, data), 1)))):
        ml.error('CHEBFUN:CHEBMATRIX:input:nonscalarcell', 'Entries in cell input to CHEBMATRIX constructor must be scalar.')
    else:
        isCheb = ml.cellfun((lambda f: ml.isa(f, 'chebfun')), data)
        if ml.ml_bool(ml.any(ml.ml_gt(ml.cellfun((lambda *_a: ml.ml_dispatch('numColumns', *_a)), ml.ml_get(data, isCheb)), 1))):
            ml.error('CHEBFUN:CHEBMATRIX:input:arraychebfun', ml.ml_horzcat('CHEBFUN entries in cell input to CHEBMATRIX constructor ', 'must be scalar.'))
    return data

# --- Bound standalone @ClassName/*.m methods ---
from . import addbc as _m_addbc
chebmatrix.addbc = _m_addbc.addbc
from . import atPoint as _m_atPoint
chebmatrix.atPoint = _m_atPoint.atPoint
from . import blockClasses as _m_blockClasses
chebmatrix.blockClasses = _m_blockClasses.blockClasses
from . import blockSizes as _m_blockSizes
chebmatrix.blockSizes = _m_blockSizes.blockSizes
from . import cat as _m_cat
chebmatrix.cat = _m_cat.cat
from . import changeTech as _m_changeTech
chebmatrix.changeTech = _m_changeTech.changeTech
from . import chebfun as _m_chebfun
chebmatrix.chebfun = _m_chebfun.chebfun
from . import deal as _m_deal
chebmatrix.deal = _m_deal.deal
from . import deflationFun as _m_deflationFun
chebmatrix.deflationFun = _m_deflationFun.deflationFun
from . import fliplr as _m_fliplr
chebmatrix.fliplr = _m_fliplr.fliplr
from . import flipud as _m_flipud
chebmatrix.flipud = _m_flipud.flipud
from . import horzcat as _m_horzcat
chebmatrix.horzcat = _m_horzcat.horzcat
from . import identity as _m_identity
chebmatrix.identity = _m_identity.identity
from . import isempty as _m_isempty
chebmatrix.isempty = _m_isempty.isempty
from . import iszero as _m_iszero
chebmatrix.iszero = _m_iszero.iszero
from . import matrix as _m_matrix
chebmatrix.matrix = _m_matrix.matrix
from . import mergeDomains as _m_mergeDomains
chebmatrix.mergeDomains = staticmethod(_m_mergeDomains.mergeDomains)
from . import minus as _m_minus
chebmatrix.minus = _m_minus.minus
from . import mpower as _m_mpower
chebmatrix.mpower = _m_mpower.mpower
from . import mtimes as _m_mtimes
chebmatrix.mtimes = _m_mtimes.mtimes
from . import norm as _m_norm
chebmatrix.norm = _m_norm.norm
from . import norms as _m_norms
chebmatrix.norms = _m_norms.norms
from . import pde15s as _m_pde15s
chebmatrix.pde15s = _m_pde15s.pde15s
from . import pde23t as _m_pde23t
chebmatrix.pde23t = _m_pde23t.pde23t
from . import plus as _m_plus
chebmatrix.plus = _m_plus.plus
from . import size as _m_size
chebmatrix.size = _m_size.size
from . import subsasgn as _m_subsasgn
chebmatrix.subsasgn = _m_subsasgn.subsasgn
from . import subsref as _m_subsref
chebmatrix.subsref = _m_subsref.subsref
from . import vertcat as _m_vertcat
chebmatrix.vertcat = _m_vertcat.vertcat

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return chebmatrix.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return chebmatrix.plus(other, self)
chebmatrix.__add__ = _dunder_add
chebmatrix.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return chebmatrix.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return chebmatrix.minus(other, self)
chebmatrix.__sub__ = _dunder_sub
chebmatrix.__rsub__ = _dunder_rsub
chebmatrix.__neg__ = lambda self: chebmatrix.uminus(self)
chebmatrix.__pos__ = lambda self: chebmatrix.uplus(self)
def _dunder_mul(self: Any, other: Any) -> Any:
    if isinstance(other, chebmatrix):
        return chebmatrix.times(self, other)
    return chebmatrix.mtimes(self, other)
def _dunder_rmul(self: Any, other: Any) -> Any:
    return chebmatrix.mtimes(other, self)
chebmatrix.__mul__ = _dunder_mul
chebmatrix.__rmul__ = _dunder_rmul
chebmatrix.__matmul__ = lambda self, other: chebmatrix.mtimes(self, other)
def _dunder_truediv(self: Any, other: Any) -> Any:
    if isinstance(other, chebmatrix):
        return chebmatrix.rdivide(self, other)
    return chebmatrix.mrdivide(self, other)
def _dunder_rtruediv(self: Any, other: Any) -> Any:
    return chebmatrix.rdivide(other, self)
chebmatrix.__truediv__ = _dunder_truediv
chebmatrix.__rtruediv__ = _dunder_rtruediv
chebmatrix.__pow__ = lambda self, other: chebmatrix.power(self, other)
chebmatrix.__rpow__ = lambda self, other: chebmatrix.power(other, self)
chebmatrix.__call__ = lambda self, *args: chebmatrix.feval(self, *args)
chebmatrix.__len__ = lambda self: int(ml.ml_scalar(chebmatrix.length(self)))
