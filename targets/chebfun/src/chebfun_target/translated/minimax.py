"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/minimax.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bary = LazySymbol('chebfun_target.translated.bary', 'bary')
baryWeights = LazySymbol('chebfun_target.translated.baryWeights', 'baryWeights')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def minimax(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        varargout = ml.ml_cell()
        status = ml.ml_empty()
        if ml.ml_bool(ml.ml_not(ml.isa(f, 'chebfun'))):
            dom = ml.ml_empty()
            domIndex = 0
            for k in ml.ml_iter(ml.ml_colon(1, ml.length(varargin))):
                if ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, k))):
                    if ml.ml_bool(ml.ml_eq(ml.length(ml.ml_cell_get(varargin, k)), 2)):
                        dom = ml.ml_cell_get(varargin, k)
                        domIndex = k
            if ml.ml_bool(ml.isempty(dom)):
                dom = ml.ml_horzcat(ml.ml_neg(1), 1)
            else:
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), domIndex)
            if ml.ml_bool(ml.ischar(f)):
                fHandle = str2op(ml.vectorize(f))
            else:
                fHandle = f
            f = chebfun(f, dom, 'splitting', 'on')
        else:
            fHandle = (lambda f=f: (lambda x: ml.feval(f, x)))()
        if ml.ml_bool(ml.ml_not(ml.isreal(f))):
            ml.error('CHEBFUN:CHEBFUN:minimax:real', 'MINIMAX only supports real valued functions.')
        if ml.ml_bool(ml.ml_gt(ml.ml_dispatch('numColumns', f), 1)):
            ml.error('CHEBFUN:CHEBFUN:minimax:quasi', 'MINIMAX does not currently support quasimatrices.')
        _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6, _out_7 = ml.ml_call_nargout(8, parseInputs, f, *(varargin[0] if varargin else ()))
        m = _out_0
        n = _out_1
        N = _out_2
        rationalMode = _out_3
        polyOutput = _out_4
        symFlag = _out_5
        xk = _out_6
        opts = _out_7
        if ml.ml_bool(ml.ml_eq(m, ml.ml_neg(1))):
            q = chebfun(1, ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))))
            p = chebfun(0, ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))))
            varargout = ml.ml_cell((p, q, (lambda p=p, q=q: (lambda x: ml.ml_rdivide(ml.feval(p, x), ml.feval(q, x))))(), ml.norm(f, 'inf'), ml.ml_empty()))
            return ml.ml_unpack_varargout(varargout, _nargout)
        if ml.ml_bool(ml.isempty(xk)):
            if ml.ml_bool(ml.ml_eq(n, 0)):
                xk = chebpts(ml.ml_add(N, 2), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))))
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, minimaxKernel, f, fHandle, m, n, N, rationalMode, xk, opts, 1)
                p = _out_0
                err = _out_1
                status = _out_2
                q = chebfun('1', ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))))
                if ml.ml_bool(polyOutput):
                    varargout = ml.ml_cell((p, err, status))
                else:
                    varargout = ml.ml_cell((p, q, p, err, status))
            else:
                try:
                    xk = cfInit(f, fHandle, m, n)
                    _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, minimaxKernel, f, fHandle, m, n, N, rationalMode, xk, opts, 1)
                    p = _out_0
                    q = _out_1
                    rh = _out_2
                    err = _out_3
                    status = _out_4
                    varargout = ml.ml_cell((p, q, rh, err, status))
                except Exception:
                    if ml.ml_bool(ml.ml_not(ml.ml_getfield(opts, 'silentFlag'))):
                        ml.disp(ml.ml_horzcat('CF-based initialization failed,', ' turning to AAA-Lawson...'))
                    status = ml.ml_setfield(status, 'success', 0)
                if ml.ml_bool(ml.ml_not(ml.ml_getfield(status, 'success'))):
                    if ml.ml_bool(ml.ml_not(ml.ml_getfield(opts, 'silentFlag'))):
                        ml.disp('Trying AAA-Lawson-based initialization...')
                    xk = AAALawsonInit(f, fHandle, m, n)
                    _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, minimaxKernel, f, fHandle, m, n, N, rationalMode, xk, opts, 1)
                    p = _out_0
                    q = _out_1
                    rh = _out_2
                    err = _out_3
                    status = _out_4
                    varargout = ml.ml_cell((p, q, rh, err, status))
                if ml.ml_bool(ml.ml_not(ml.ml_getfield(status, 'success'))):
                    xk = cdfInit(f, fHandle, m, n, symFlag, opts, 1)
                    _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, minimaxKernel, f, fHandle, m, n, N, rationalMode, xk, opts, 1)
                    p = _out_0
                    q = _out_1
                    rh = _out_2
                    err = _out_3
                    status = _out_4
                    varargout = ml.ml_cell((p, q, rh, err, status))
                if ml.ml_bool(ml.ml_not(ml.ml_getfield(status, 'success'))):
                    xk = cdfInit(f, fHandle, m, n, symFlag, opts, 2)
                    _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, minimaxKernel, f, fHandle, m, n, N, rationalMode, xk, opts, 1)
                    p = _out_0
                    q = _out_1
                    rh = _out_2
                    err = _out_3
                    status = _out_4
                    varargout = ml.ml_cell((p, q, rh, err, status))
                if ml.ml_bool(ml.ml_not(ml.ml_getfield(status, 'success'))):
                    ml.error('CHEBFUN:CHEBFUN:minimax:failure', ml.ml_horzcat('MINIMAX failed to produce the best approximant. ', 'If the accuracy is close to machine precision, ', "it may be that what you've asked for is unachievable ", 'in floating-point arithmetic. In such a case, try ', 'reducing the degree to get a clean best approximant.'))
        else:
            if ml.ml_bool(ml.ml_eq(n, 0)):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, minimaxKernel, f, fHandle, m, n, N, rationalMode, xk, opts, 1)
                p = _out_0
                err = _out_1
                status = _out_2
                q = chebfun('1', ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))))
                if ml.ml_bool(polyOutput):
                    varargout = ml.ml_cell((p, err, status))
                else:
                    varargout = ml.ml_cell((p, q, p, err, status))
            else:
                _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, minimaxKernel, f, fHandle, m, n, N, rationalMode, xk, opts, 1)
                p = _out_0
                q = _out_1
                rh = _out_2
                err = _out_3
                status = _out_4
                varargout = ml.ml_cell((p, q, rh, err, status))
        return ml.ml_unpack_varargout(varargout, _nargout)

def cfInit(f: Any = _UNSET, fHandle: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET) -> Any:
    xk = ml.ml_empty()
    # command: warning off
    ml.warning('off')
    if ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(f, 'funs')), 1)):
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'cf', f, m, n)
        p = _out_0
        q = _out_1
        pqh = (lambda p=p, q=q: (lambda x: ml.ml_rdivide(ml.feval(p, x), ml.feval(q, x))))()
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, exchange, ml.ml_empty(), 0, 2, f, fHandle, p, pqh, ml.ml_add(ml.ml_add(m, n), 2), n)
        xk = _out_0
        flag = _out_3
    else:
        try:
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'cf', f, m, n, ml.ml_mtimes(50, ml.ml_add(m, n)))
            p = _out_0
            q = _out_1
            pqh = (lambda p=p, q=q: (lambda x: ml.ml_rdivide(ml.feval(p, x), ml.feval(q, x))))()
            _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, exchange, ml.ml_empty(), 0, 2, f, fHandle, p, pqh, ml.ml_add(ml.ml_add(m, n), 2), n)
            xk = _out_0
            flag = _out_3
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            flag = 0
    # command: warning on
    ml.warning('on')
    if ml.ml_bool(ml.ml_eq(flag, 0)):
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, minimax, f, ml.ml_add(m, n))
        status = _out_2
        xk = ml.ml_getfield(status, 'xk')
    return xk

def AAALawsonInit(f: Any = _UNSET, fHandle: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET) -> Any:
    xk = ml.ml_empty()
    NN = ml.max(ml.ml_mtimes(10, ml.max(m, n)), ml.round(ml.ml_mrdivide(1e5, ml.max(m, n))))
    dom = domain(f)
    Z = ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, ml.ml_end(dom, 0, 1)), NN)
    F = ml.ml_get(fHandle, Z)
    _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, aaamn_lawson, F, Z, m, n)
    r = _out_0
    xk = _out_4
    xk = findReference(f, fHandle, r, m, n, xk)
    for it in ml.ml_iter(ml.ml_colon(1, 2)):
        num = ml.round(ml.ml_mrdivide(NN, ml.length(xk)))
        Z = ml.ml_empty()
        for ii in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(ml.length(xk), 1))):
            Z = ml.ml_horzcat(Z, ml.linspace(ml.ml_get(xk, ii), ml.ml_get(xk, ml.ml_add(ii, 1)), num))
        Z = ml.unique(Z)
        Z = ml.ml_get(Z, ml.ML_COLON)
        F = ml.feval(f, Z)
        _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, aaamn_lawson, F, Z, m, n)
        r = _out_0
        xk = _out_4
        xk = findReference(f, fHandle, r, m, n, xk)
    return xk

def cdfInit(f: Any = _UNSET, fHandle: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, symFlag: Any = _UNSET, opts: Any = _UNSET, step: Any = _UNSET) -> Any:
    xk = ml.ml_empty()
    status = ml.ml_empty()
    newlineCounter = 0
    stepSize = step
    if ml.ml_bool(ml.ml_gt(symFlag, 0)):
        stepSize = ml.ml_mtimes(2, step)
    if ml.ml_bool(ml.ml_not(ml.ml_getfield(opts, 'silentFlag'))):
        text = ml.ml_horzcat('Trying CDF-based initialization with step size ', ml.num2str(stepSize), '...')
        ml.disp(text)
    if ml.ml_bool(ml.ml_le(ml.abs(ml.ml_sub(m, n)), 2)):
        minValue = ml.min(m, n)
        minValue = ml.ml_sub(minValue, ml.rem(minValue, stepSize))
        k = ml.ml_mrdivide(minValue, stepSize)
        k = ml.ml_sub(k, ml.ml_sub(3, step))
        startM = ml.ml_sub(m, ml.ml_mtimes(stepSize, k))
        startN = ml.ml_sub(n, ml.ml_mtimes(stepSize, k))
        xk = cfInit(f, fHandle, startM, startN)
        _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, minimaxKernel, f, fHandle, startM, startN, ml.ml_add(startM, startN), ml.true, xk, opts, 0)
        status = _out_4
        if ml.ml_bool(ml.ml_getfield(status, 'success')):
            while ml.ml_bool((ml.ml_bool(ml.ml_lt(startM, ml.ml_sub(m, stepSize))) and ml.ml_bool(ml.ml_eq(ml.ml_getfield(status, 'success'), 1)))):
                startM = ml.ml_add(startM, stepSize)
                startN = ml.ml_add(startN, stepSize)
                newlineCounter = ml.ml_add(newlineCounter, 1)
                if ml.ml_bool(ml.ml_eq(newlineCounter, 10)):
                    newlineCounter = 0
                    if ml.ml_bool(ml.ml_not(ml.ml_getfield(opts, 'silentFlag'))):
                        ml.fprintf('\\n')
                if ml.ml_bool(ml.ml_not(ml.ml_getfield(opts, 'silentFlag'))):
                    ml.fprintf('(%d,%d) ', startM, startN)
                xk = refGen(f, ml.ml_getfield(status, 'xk'), ml.ml_add(ml.ml_add(startM, startN), 2), symFlag)
                _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, minimaxKernel, f, fHandle, startM, startN, ml.ml_add(startM, startN), ml.true, xk, opts, 0)
                status = _out_4
        if ml.ml_bool(ml.ml_getfield(status, 'success')):
            xk = refGen(f, ml.ml_getfield(status, 'xk'), ml.ml_add(ml.ml_add(m, n), 2), symFlag)
            if ml.ml_bool(ml.ml_not(ml.ml_getfield(opts, 'silentFlag'))):
                ml.fprintf('(%d,%d)\\n', m, n)
        else:
            if ml.ml_bool(ml.ml_not(ml.ml_getfield(opts, 'silentFlag'))):
                ml.fprintf('\\n')
                text = ml.ml_horzcat('Initialization failed using CDF with step', ' size ', ml.num2str(stepSize), '...')
                ml.disp(text)
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, minimax, f, ml.ml_add(m, n))
            status = _out_2
            xk = ml.ml_getfield(status, 'xk')
    else:
        if ml.ml_bool(ml.ml_lt(m, n)):
            minValue = ml.ml_sub(m, ml.rem(m, stepSize))
            k = ml.ml_mrdivide(minValue, stepSize)
            hM = ml.ml_sub(m, ml.ml_mtimes(stepSize, k))
            hN = ml.ml_sub(n, ml.ml_mtimes(stepSize, k))
            hminValue = ml.ml_sub(hN, ml.rem(hN, stepSize))
            hk = ml.ml_mrdivide(hminValue, stepSize)
            startN = ml.ml_sub(hN, ml.ml_mtimes(stepSize, hk))
            xk = cfInit(f, fHandle, hM, startN)
            _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, minimaxKernel, f, fHandle, hM, startN, ml.ml_add(hM, startN), ml.true, xk, opts, 0)
            status = _out_4
            if ml.ml_bool(ml.ml_getfield(status, 'success')):
                while ml.ml_bool((ml.ml_bool(ml.ml_lt(startN, ml.ml_sub(hN, stepSize))) and ml.ml_bool(ml.ml_getfield(status, 'success')))):
                    startN = ml.ml_add(startN, stepSize)
                    xk = refGen(f, ml.ml_getfield(status, 'xk'), ml.ml_add(ml.ml_add(hM, startN), 2), 0)
                    newlineCounter = ml.ml_add(newlineCounter, 1)
                    if ml.ml_bool(ml.ml_eq(newlineCounter, 10)):
                        newlineCounter = 0
                        if ml.ml_bool(ml.ml_not(ml.ml_getfield(opts, 'silentFlag'))):
                            ml.fprintf('\\n')
                    if ml.ml_bool(ml.ml_not(ml.ml_getfield(opts, 'silentFlag'))):
                        ml.fprintf('(%d,%d) ', hM, startN)
                    _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, minimaxKernel, f, fHandle, hM, startN, ml.ml_add(hM, startN), ml.true, xk, opts, 0)
                    status = _out_4
            if ml.ml_bool(ml.ml_not(ml.ml_getfield(status, 'success'))):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, minimax, f, ml.ml_add(hM, hN))
                status = _out_2
            status = ml.ml_setfield(status, 'success', 1)
            while ml.ml_bool((ml.ml_bool(ml.ml_lt(hM, ml.ml_sub(m, stepSize))) and ml.ml_bool(ml.ml_getfield(status, 'success')))):
                hM = ml.ml_add(hM, stepSize)
                hN = ml.ml_add(hN, stepSize)
                xk = refGen(f, ml.ml_getfield(status, 'xk'), ml.ml_add(ml.ml_add(hM, hN), 2), symFlag)
                newlineCounter = ml.ml_add(newlineCounter, 1)
                if ml.ml_bool(ml.ml_eq(newlineCounter, 10)):
                    newlineCounter = 0
                    if ml.ml_bool(ml.ml_not(ml.ml_getfield(opts, 'silentFlag'))):
                        ml.fprintf('\\n')
                if ml.ml_bool(ml.ml_not(ml.ml_getfield(opts, 'silentFlag'))):
                    ml.fprintf('(%d,%d) ', hM, hN)
                _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, minimaxKernel, f, fHandle, hM, hN, ml.ml_add(hM, hN), ml.true, xk, opts, 0)
                status = _out_4
            if ml.ml_bool(ml.ml_getfield(status, 'success')):
                xk = refGen(f, ml.ml_getfield(status, 'xk'), ml.ml_add(ml.ml_add(m, n), 2), 0)
                if ml.ml_bool(ml.ml_not(ml.ml_getfield(opts, 'silentFlag'))):
                    ml.fprintf('(%d,%d)\\n', m, n)
            else:
                if ml.ml_bool(ml.ml_not(ml.ml_getfield(opts, 'silentFlag'))):
                    ml.fprintf('\\n')
                    text = ml.ml_horzcat('Initialization failed using CDF with ', 'step size ', ml.num2str(stepSize))
                    ml.disp(text)
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, minimax, f, ml.ml_add(m, n))
                status = _out_2
                xk = ml.ml_getfield(status, 'xk')
        else:
            minValue = ml.ml_sub(n, ml.rem(n, stepSize))
            k = ml.ml_mrdivide(minValue, stepSize)
            startM = ml.ml_sub(m, ml.ml_mtimes(stepSize, k))
            startN = ml.ml_sub(n, ml.ml_mtimes(stepSize, k))
            xk = cfInit(f, fHandle, startM, startN)
            _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, minimaxKernel, f, fHandle, startM, startN, ml.ml_add(startM, startN), ml.true, xk, opts, 0)
            status = _out_4
            if ml.ml_bool(ml.ml_getfield(status, 'success')):
                while ml.ml_bool((ml.ml_bool(ml.ml_lt(startM, ml.ml_sub(m, stepSize))) and ml.ml_bool(ml.ml_getfield(status, 'success')))):
                    startM = ml.ml_add(startM, stepSize)
                    startN = ml.ml_add(startN, stepSize)
                    newlineCounter = ml.ml_add(newlineCounter, 1)
                    if ml.ml_bool(ml.ml_eq(newlineCounter, 10)):
                        newlineCounter = 0
                        if ml.ml_bool(ml.ml_not(ml.ml_getfield(opts, 'silentFlag'))):
                            ml.fprintf('\\n')
                    if ml.ml_bool(ml.ml_not(ml.ml_getfield(opts, 'silentFlag'))):
                        ml.fprintf('(%d,%d) ', startM, startN)
                    xk = refGen(f, ml.ml_getfield(status, 'xk'), ml.ml_add(ml.ml_add(startM, startN), 2), symFlag)
                    _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, minimaxKernel, f, fHandle, startM, startN, ml.ml_add(startM, startN), ml.true, xk, opts, 0)
                    status = _out_4
            if ml.ml_bool(ml.ml_getfield(status, 'success')):
                xk = refGen(f, ml.ml_getfield(status, 'xk'), ml.ml_add(ml.ml_add(m, n), 2), symFlag)
                if ml.ml_bool(ml.ml_not(ml.ml_getfield(opts, 'silentFlag'))):
                    ml.fprintf('(%d,%d)\\n', m, n)
            else:
                if ml.ml_bool(ml.ml_not(ml.ml_getfield(opts, 'silentFlag'))):
                    ml.fprintf('\\n')
                    text = ml.ml_horzcat('Initialization failed using CDF with ', 'step size ', ml.num2str(stepSize))
                    ml.disp(text)
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, minimax, f, ml.ml_add(m, n))
                status = _out_2
                xk = ml.ml_getfield(status, 'xk')
    if ml.ml_bool(ml.ml_not(ml.ml_getfield(opts, 'silentFlag'))):
        ml.fprintf('\\n')
    return xk

def minimaxKernel(f: Any = _UNSET, fHandle: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, N: Any = _UNSET, rationalMode: Any = _UNSET, xk: Any = _UNSET, opts: Any = _UNSET, dialogFlag: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if opts is not _UNSET:
            opts = ml.ml_copy(opts)
        varargout = ml.ml_cell()
        status = ml.ml_empty()
        normf = ml.ml_getfield(opts, 'normf')
        dom = ml.ml_getfield(opts, 'dom')
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(m, ml.ml_neg(1))) and ml.ml_bool(dialogFlag))):
            q = chebfun(1, dom)
            p = chebfun(0, dom)
            varargout = ml.ml_cell((p, q, (lambda p=p, q=q: (lambda x: ml.ml_rdivide(ml.feval(p, x), ml.feval(q, x))))(), ml.norm(f, ml.inf), ml.ml_empty()))
            return ml.ml_unpack_varargout(varargout, _nargout)
        elif ml.ml_bool(ml.ml_eq(m, ml.ml_neg(1))):
            q = ml.ml_empty()
            p = ml.ml_empty()
            varargout = ml.ml_cell((p, q, ml.ml_empty(), ml.ml_empty(), ml.ml_empty()))
            return ml.ml_unpack_varargout(varargout, _nargout)
        if ml.ml_bool(ml.ml_eq(n, 0)):
            q = chebfun(1, dom)
        iter = 0
        delta = ml.max(normf, ml.eps)
        deltamin = ml.inf
        diffx = 1
        xo = xk
        if ml.ml_bool((ml.ml_bool(ml.ml_getfield(opts, 'displayIter')) and ml.ml_bool(dialogFlag))):
            ml.disp('It.   Max(|Error|)     |ErrorRef|    Delta ErrorRef    Delta Ref     m  n')
        err = normf
        h = ml.ml_add(ml.ml_mtimes(2, err), 1)
        interpSuccess = 1
        while ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.ml_mrdivide(ml.abs(ml.ml_sub(ml.abs(h), ml.abs(err))), ml.abs(err)), ml.ml_getfield(opts, 'tol'))) and ml.ml_bool(ml.ml_lt(iter, ml.ml_getfield(opts, 'maxIter'))))) and ml.ml_bool(ml.ml_gt(diffx, 0)))) and ml.ml_bool(interpSuccess))):
            hpre = h
            if ml.ml_bool(ml.ml_lt(ml.ml_mrdivide(ml.abs(ml.ml_sub(ml.abs(h), ml.abs(err))), normf), 1e-14)):
                break
            if ml.ml_bool(ml.ml_eq(n, 0)):
                fk = ml.ml_get(fHandle, xk)
                w = baryWeights(xk)
                _out_0, _out_1 = ml.ml_call_nargout(2, computeTrialFunctionPolynomial, fk, xk, w, m, N, dom)
                p = _out_0
                h = _out_1
                if ml.ml_bool(ml.ml_eq(h, 0)):
                    h = 1e-19
                rh = (lambda x: 0)
                _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, exchange, xk, h, 2, f, fHandle, p, rh, ml.ml_add(N, 2), n)
                xk = _out_0
                err = _out_1
                err_handle = _out_2
                if ml.ml_bool(ml.ml_gt(ml.ml_mrdivide(err, normf), 1e5)):
                    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, exchange, xo, h, 1, f, fHandle, p, rh, ml.ml_add(N, 2), n)
                    xk = _out_0
                    err = _out_1
                    err_handle = _out_2
                diffx = ml.max(ml.abs(ml.ml_sub(xo, xk)))
                delta = ml.ml_sub(err, ml.abs(h))
                if ml.ml_bool(ml.ml_lt(delta, deltamin)):
                    pmin = p
                    errmin = err
                    xkmin = xk
                    deltamin = delta
            else:
                err = ml.inf
                _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6, _out_7 = ml.ml_call_nargout(8, computeTrialFunctionRational, f, fHandle, xk, m, n, hpre, dialogFlag, ml.ml_getfield(opts, 'silentFlag'))
                p = _out_0
                q = _out_1
                rh = _out_2
                h = _out_3
                interpSuccess = _out_4
                tk = _out_5
                alpha = _out_6
                beta = _out_7
                if ml.ml_bool(ml.ml_eq(h, 0)):
                    h = 1e-19
                if ml.ml_bool(ml.ml_eq(interpSuccess, 1)):
                    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, exchange, xk, h, 2, f, fHandle, p, rh, ml.ml_add(N, 2), n)
                    xk = _out_0
                    err = _out_1
                    err_handle = _out_2
                    diffx = ml.max(ml.abs(ml.ml_sub(xo, xk)))
                    delta = ml.ml_sub(err, ml.abs(h))
                    if ml.ml_bool(ml.ml_lt(ml.ml_mtimes(ml.ml_getfield(opts, 'tol'), ml.norm(ml.ml_get(err_handle, xk), ml.inf)), ml.ml_mtimes(normf, 1e-14))):
                        opts = ml.ml_setfield(opts, 'tol', ml.ml_mrdivide(ml.ml_mtimes(normf, 1e-13), ml.norm(ml.ml_get(err_handle, xk), ml.inf)))
                        opts = ml.ml_setfield(opts, 'tol', ml.min(ml.ml_getfield(opts, 'tol'), 0.1))
            if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_getfield(opts, 'plotIter')) and ml.ml_bool(interpSuccess))) and ml.ml_bool(dialogFlag))):
                doPlotIter(xo, xk, err_handle, h, dom)
            if ml.ml_bool((ml.ml_bool(ml.ml_getfield(opts, 'displayIter')) and ml.ml_bool(dialogFlag))):
                doDisplayIter(iter, err, h, delta, normf, diffx, m, n)
            xo = xk
            iter = ml.ml_add(iter, 1)
        if ml.ml_bool(ml.ml_eq(n, 0)):
            p = pmin
            err = errmin
            xk = xkmin
            delta = deltamin
        if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.ml_mrdivide(ml.abs(ml.ml_sub(ml.abs(h), ml.abs(err))), ml.abs(err)), ml.ml_getfield(opts, 'tol'))) and ml.ml_bool(ml.ml_ge(ml.ml_mrdivide(ml.abs(ml.ml_sub(ml.abs(h), ml.abs(err))), normf), 1e-14)))) and ml.ml_bool(dialogFlag))) and ml.ml_bool(interpSuccess))):
            ml.warning('CHEBFUN:CHEBFUN:minimax:convergence', ml.ml_horzcat('minimax algorithm did not converge after ', ml.num2str(iter), ' iterations to the tolerance ', ml.num2str(ml.ml_getfield(opts, 'tol')), '.'))
        status = ml.ml_setfield(status, 'delta', ml.ml_mrdivide(delta, normf))
        status = ml.ml_setfield(status, 'iter', iter)
        status = ml.ml_setfield(status, 'diffx', diffx)
        status = ml.ml_setfield(status, 'xk', xk)
        status = ml.ml_setfield(status, 'success', interpSuccess)
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_getfield(status, 'success')) and ml.ml_bool(dialogFlag))) and ml.ml_bool(rationalMode))):
            _out_0, _out_1 = ml.ml_call_nargout(2, pzeros, tk, alpha, beta, rh, m, n, dom)
            status = ml.ml_setfield(status, 'zer', _out_0)
            status = ml.ml_setfield(status, 'pol', _out_1)
        else:
            status = ml.ml_setfield(status, 'zer', ml.ml_empty())
            status = ml.ml_setfield(status, 'pol', ml.ml_empty())
        if ml.ml_bool(ml.ml_not(ml.isempty(p))):
            p = ml.ml_dispatch('simplify', p)
        if ml.ml_bool(rationalMode):
            varargout = ml.ml_cell((p, q, rh, err, status))
        else:
            varargout = ml.ml_cell((p, err, status))
        return ml.ml_unpack_varargout(varargout, _nargout)

def parseInputs(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        m = ml.ml_empty()
        n = ml.ml_empty()
        N = ml.ml_empty()
        rationalMode = ml.ml_empty()
        polyOutput = ml.ml_empty()
        symFlag = ml.ml_empty()
        xk = ml.ml_empty()
        opts = ml.ml_empty()
        opts = ml.ml_setfield(opts, 'silentFlag', 0)
        isSilent = 0
        for k in ml.ml_iter(ml.ml_colon(1, ml.length(varargin))):
            if ml.ml_bool((ml.ml_bool(ml.ischar(ml.ml_cell_get(varargin, k))) and ml.ml_bool(ml.strcmpi('silent', ml.ml_cell_get(varargin, k))))):
                opts = ml.ml_setfield(opts, 'silentFlag', k)
                isSilent = 1
        if ml.ml_bool(ml.ml_getfield(opts, 'silentFlag')):
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_getfield(opts, 'silentFlag'))
        polyOutput = ml.true
        if ml.ml_bool(ml.ml_not(ml.mod(ml.ml_sub(_nargin, isSilent), 2))):
            m = ml.ml_cell_get(varargin, 1)
            n = 0
            rationalMode = ml.false
            symFlag = 0
            varargin = ml.ml_get(varargin, ml.ml_colon(2, ml.ml_end(varargin, 0, 1)))
        else:
            polyOutput = ml.false
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, adjustDegreesForSymmetries, f, ml.ml_cell_get(varargin, 1), ml.ml_cell_get(varargin, 2))
            m = _out_0
            n = _out_1
            symFlag = _out_2
            if ml.ml_bool(ml.ml_eq(n, 0)):
                rationalMode = ml.false
            else:
                rationalMode = ml.true
            varargin = ml.ml_get(varargin, ml.ml_colon(3, ml.ml_end(varargin, 0, 1)))
        N = ml.ml_add(m, n)
        if ml.ml_bool(rationalMode):
            opts = ml.ml_setfield(opts, 'tol', 1e-4)
            opts = ml.ml_setfield(opts, 'maxIter', ml.ml_add(10, ml.round(ml.ml_mrdivide(ml.max(m, n), 2))))
        else:
            opts = ml.ml_setfield(opts, 'tol', ml.ml_mtimes(1e-14, ml.ml_add(ml.ml_mpower(N, 2), 10)))
            opts = ml.ml_setfield(opts, 'maxIter', 30)
        opts = ml.ml_setfield(opts, 'displayIter', ml.false)
        opts = ml.ml_setfield(opts, 'plotIter', ml.false)
        opts = ml.ml_setfield(opts, 'dom', ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))))
        opts = ml.ml_setfield(opts, 'normf', ml.norm(f))
        xk = ml.ml_empty()
        for k in ml.ml_iter(ml.ml_colon(1, ml.length(varargin), 2)):
            if ml.ml_bool(ml.strcmpi('tol', ml.ml_cell_get(varargin, k))):
                opts = ml.ml_setfield(opts, 'tol', ml.ml_cell_get(varargin, ml.ml_add(k, 1)))
            elif ml.ml_bool(ml.strcmpi('maxiter', ml.ml_cell_get(varargin, k))):
                opts = ml.ml_setfield(opts, 'maxIter', ml.ml_cell_get(varargin, ml.ml_add(k, 1)))
            elif ml.ml_bool(ml.strcmpi('display', ml.ml_cell_get(varargin, k))):
                opts = ml.ml_setfield(opts, 'displayIter', ml.true)
            elif ml.ml_bool(ml.strcmpi('plotfcns', ml.ml_cell_get(varargin, k))):
                opts = ml.ml_setfield(opts, 'plotIter', ml.true)
            elif ml.ml_bool(ml.strcmpi('plot', ml.ml_cell_get(varargin, k))):
                opts = ml.ml_setfield(opts, 'plotIter', ml.true)
            elif ml.ml_bool(ml.strcmpi('init', ml.ml_cell_get(varargin, k))):
                xk = ml.ml_cell_get(varargin, ml.ml_add(k, 1))
            else:
                ml.error('CHEBFUN:CHEBFUN:minimax:badInput', 'Unrecognized sequence of input parameters.')
        return ml.ml_return_n(_nargout, m, n, N, rationalMode, polyOutput, symFlag, xk, opts)

def adjustDegreesForSymmetries(f: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        symFlag = ml.ml_empty()
        c = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.numel(ml.ml_getfield(f, 'funs')), 1)) or ml.ml_bool(ml.ml_gt(ml.length(f), 128)))):
            f = chebfun(f, ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))), 128)
        symFlag = 0
        c = ml.chebcoeffs(f, ml.length(f))
        c = ml.ml_set_cow(c, ml.ml_mtimes(2, ml.ml_get(c, 1)), 1)
        if ml.ml_bool(ml.ml_lt(ml.ml_mrdivide(ml.max(ml.abs(ml.ml_get(c, ml.ml_colon(2, ml.ml_end(c, 0, 1), 2)))), ml.ml_dispatch('vscale', f)), ml.eps)):
            symFlag = 1
            if ml.ml_bool(ml.ml_eq(ml.mod(m, 2), 1)):
                m = ml.max(ml.ml_sub(m, 1), 0)
            if ml.ml_bool(ml.ml_eq(ml.mod(n, 2), 1)):
                n = ml.max(ml.ml_sub(n, 1), 0)
        elif ml.ml_bool(ml.ml_lt(ml.ml_mrdivide(ml.max(ml.abs(ml.ml_get(c, ml.ml_colon(1, ml.ml_end(c, 0, 1), 2)))), ml.ml_dispatch('vscale', f)), ml.eps)):
            symFlag = 2
            if ml.ml_bool(ml.ml_not(ml.mod(m, 2))):
                m = ml.ml_sub(m, 1)
            if ml.ml_bool(ml.mod(n, 2)):
                n = ml.ml_sub(n, 1)
        return ml.ml_return_n(_nargout, m, n, symFlag)

def computeTrialFunctionPolynomial(fk: Any = _UNSET, xk: Any = _UNSET, w: Any = _UNSET, m: Any = _UNSET, N: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        p = ml.ml_empty()
        h = ml.ml_empty()
        sigma = ml.ml_empty()
        sigma = ml.ones(ml.ml_add(N, 2), 1)
        sigma = ml.ml_set_cow(sigma, ml.ml_neg(1), ml.ml_colon(2, ml.ml_end(sigma, 0, 1), 2))
        h = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_ctranspose(w), fk), ml.ml_mtimes(ml.ml_ctranspose(w), sigma))
        pk = ml.ml_sub(fk, ml.ml_mtimes(h, sigma))
        p = chebfun((lambda pk=pk, w=w, xk=xk: (lambda x: bary(x, pk, xk, w)))(), dom, ml.ml_add(m, 1))
        return ml.ml_return_n(_nargout, p, h)

def computeTrialFunctionRational(f: Any = _UNSET, fHandle: Any = _UNSET, xk: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, hpre: Any = _UNSET, dialogFlag: Any = _UNSET, silentFlag: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if xk is not _UNSET:
            xk = ml.ml_copy(xk)
        p = ml.ml_empty()
        q = ml.ml_empty()
        rh = ml.ml_empty()
        h = ml.ml_empty()
        interpSuccess = ml.ml_empty()
        xsupport = ml.ml_empty()
        wN = ml.ml_empty()
        wD = ml.ml_empty()
        Cstar = ml.ml_empty()
        Delta = ml.ml_empty()
        Xkdiff = ml.ml_empty()
        Xtdiff = ml.ml_empty()
        checksign = ml.ml_empty()
        ixx = ml.ml_empty()
        nodevec = ml.ml_empty()
        nodex = ml.ml_empty()
        nrm = ml.ml_empty()
        pvals = ml.ml_empty()
        qvals = ml.ml_empty()
        xother = ml.ml_empty()
        xotherind = ml.ml_empty()
        xsuppind = ml.ml_empty()
        fk = ml.ml_get(fHandle, xk)
        xsupport = ml.ml_get(xk, ml.ml_colon(2, ml.ml_end(xk, 0, 1), 2))
        xsuppind = ml.ml_colon(2, ml.length(xk), 2)
        xadd = ml.ml_get(xk, ml.ml_colon(1, ml.ml_end(xk, 0, 1), 2))
        xother = xadd
        xotherind = ml.ml_colon(1, ml.length(xk), 2)
        if ml.ml_bool(ml.ml_ne(m, n)):
            xadd = xother
            _out_0, _out_1 = ml.ml_call_nargout(2, leja, xadd, 1, ml.length(xadd))
            xadd = _out_0
            xsupport = ml.ml_vertcat(xsupport, ml.ml_get(xadd, ml.ml_colon(1, ml.ml_sub(ml.ml_add(ml.max(m, n), 1), ml.length(xsupport)))))
            xother = ml.zeros(ml.ml_sub(ml.ml_sub(ml.ml_add(ml.ml_add(m, n), 2), ml.max(m, n)), 1), 1)
            xotherind = ml.zeros(ml.ml_sub(ml.ml_sub(ml.ml_add(ml.ml_add(m, n), 2), ml.max(m, n)), 1), 1)
            xsuppind = ml.zeros(ml.ml_add(ml.max(m, n), 1), 1)
            iother = 1
            isupp = 1
            for ii in ml.ml_iter(ml.ml_colon(1, ml.length(xk))):
                if ml.ml_bool(ml.ml_not(ml.ismember(ml.ml_get(xk, ii), xsupport))):
                    xother = ml.ml_set_cow(xother, ml.ml_get(xk, ii), iother)
                    xotherind = ml.ml_set_cow(xotherind, ii, iother)
                    iother = ml.ml_add(iother, 1)
                else:
                    xsuppind = ml.ml_set_cow(xsuppind, ii, isupp)
                    isupp = ml.ml_add(isupp, 1)
        xsupport = ml.sort(xsupport, 'ascend')
        if ml.ml_bool(ml.ml_ne(m, n)):
            Qmn = orthspace(xsupport, ml.abs(ml.ml_sub(m, n)), ml.ones(ml.length(xsupport), 1))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, Qmn)
            Qmnall = _out_0
        C = ml.ml_rdivide(1, ml.bsxfun(ml.ml_sub, xk, ml.ml_transpose(xsupport)))
        Xkdiff = ml.abs(ml.bsxfun(ml.ml_sub, xk, ml.ml_transpose(xk)))
        Xkdiff = ml.ml_set_cow(Xkdiff, 1, ml.ml_ne(ml.eye(ml.size(Xkdiff)), 0))
        Xtdiff = ml.abs(ml.bsxfun(ml.ml_sub, xother, ml.ml_transpose(xsupport)))
        ST = ml.sum(ml.log(ml.ml_transpose(Xtdiff)))
        SX = ml.sum(ml.log(Xkdiff))
        VV = ml.exp(ml.ml_sub(ml.ml_transpose(ST), ml.ml_mtimes(0.5, ml.ml_transpose(ml.ml_get(SX, xotherind)))))
        VV = ml.ml_mtimes(VV, ml.ones(1, ml.length(xsupport)))
        Div = ml.bsxfun(ml.ml_sub, xother, ml.ml_transpose(xsupport))
        C1 = ml.ml_rdivide(VV, Div)
        Xtdiff = ml.abs(ml.bsxfun(ml.ml_sub, xsupport, ml.ml_transpose(xsupport)))
        Xtdiff = ml.ml_set_cow(Xtdiff, 1, ml.ml_ne(ml.eye(ml.size(Xtdiff)), 0))
        ST = ml.sum(ml.log(ml.ml_transpose(Xtdiff)))
        SX = ml.sum(ml.log(Xkdiff))
        C2 = ml.diag(ml.exp(ml.ml_sub(ml.ml_transpose(ST), ml.ml_mtimes(0.5, ml.ml_transpose(ml.ml_get(SX, xsuppind))))))
        Cstar = ml.ml_vertcat(C1, C2)
        Cstar = ml.ml_set_cow(Cstar, C2, xsuppind, ml.ML_COLON)
        Cstar = ml.ml_set_cow(Cstar, C1, xotherind, ml.ML_COLON)
        if ml.ml_bool(ml.ml_eq(m, n)):
            nrm = ml.zeros(1, ml.size(Cstar, 1))
            for ii in ml.ml_iter(ml.ml_colon(1, ml.length(nrm))):
                nrm = ml.ml_set_cow(nrm, ml.norm(ml.ml_get(Cstar, ii, ml.ML_COLON)), ii)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, nrm, 'descend')
            ix = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_get(Cstar, ix, ml.ML_COLON), 0)
            Q = _out_0
            R = _out_1
            ixx = ml.ml_set_cow(ixx, ml.ml_colon(1, ml.length(ix)), ix)
            Q = ml.ml_get(Q, ixx, ml.ML_COLON)
        elif ml.ml_bool(ml.ml_gt(m, n)):
            nrm = ml.zeros(1, ml.size(Cstar, 1))
            for ii in ml.ml_iter(ml.ml_colon(1, ml.length(nrm))):
                nrm = ml.ml_set_cow(nrm, ml.norm(ml.ml_get(Cstar, ii, ml.ML_COLON)), ii)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, nrm, 'descend')
            ix = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_mtimes(ml.ml_get(Cstar, ix, ml.ML_COLON), Qmn), 0)
            Q = _out_0
            R = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_mtimes(ml.ml_get(Cstar, ix, ml.ML_COLON), Qmnall), 0)
            Qall = _out_0
            Rall = _out_1
            ixx = ml.ml_set_cow(ixx, ml.ml_colon(1, ml.length(ix)), ix)
            Q = ml.ml_get(Q, ixx, ml.ML_COLON)
            Qall = ml.ml_get(Qall, ixx, ml.ML_COLON)
        else:
            nrm = ml.zeros(1, ml.size(Cstar, 1))
            for ii in ml.ml_iter(ml.ml_colon(1, ml.length(nrm))):
                nrm = ml.ml_set_cow(nrm, ml.norm(ml.ml_get(Cstar, ii, ml.ML_COLON)), ii)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, nrm, 'descend')
            ix = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_get(Cstar, ix, ml.ML_COLON), 0)
            Q = _out_0
            R = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_mtimes(ml.ml_get(Cstar, ix, ml.ML_COLON), Qmn), 0)
            Qpart = _out_0
            Rpart = _out_1
            ixx = ml.ml_set_cow(ixx, ml.ml_colon(1, ml.length(ix)), ix)
            Q = ml.ml_get(Q, ixx, ml.ML_COLON)
            Qpart = ml.ml_get(Qpart, ixx, ml.ML_COLON)
        S = ml.diag(ml.ml_power(ml.ml_neg(1), ml.ml_colon(0, ml.ml_sub(ml.length(xk), 1))))
        QSQ = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_ctranspose(Q), S), ml.diag(fk)), Q)
        QSQ = ml.ml_mrdivide(ml.ml_add(QSQ, ml.ml_ctranspose(QSQ)), 2)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.eig, ml.ml_neg(QSQ))
        VR = _out_0
        d = _out_1
        beta = ml.ml_mldivide(R, VR)
        if ml.ml_bool(ml.ml_eq(m, n)):
            alpha = ml.ml_mldivide(R, ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(ml.ml_ctranspose(Q)), ml.diag(fk)), Q), VR))
        elif ml.ml_bool(ml.ml_gt(m, n)):
            alpha = ml.ml_mtimes(Qmnall, ml.ml_mldivide(Rall, ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_ctranspose(Qall), ml.diag(ml.ml_neg(fk))), Q), VR)))
        else:
            alpha = ml.ml_mldivide(Rpart, ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_ctranspose(Qpart), ml.diag(ml.ml_neg(fk))), Q), VR))
        vt = ml.ml_vertcat(alpha, beta)
        if ml.ml_bool(ml.ml_le(m, n)):
            bet = ml.ml_get(vt, ml.ml_colon(ml.ml_add(ml.ml_add(m, 1), 1), ml.ml_end(vt, 0, 2)), ml.ML_COLON)
        else:
            bet = ml.ml_mtimes(Qmn, ml.ml_get(vt, ml.ml_colon(ml.ml_add(ml.ml_add(m, 1), 1), ml.ml_end(vt, 0, 2)), ml.ML_COLON))
        Dvals = ml.ml_mtimes(C, bet)
        node = (lambda xsupport=xsupport: (lambda z: ml.prod(ml.ml_sub(z, xsupport))))()
        nodevec = xother
        for ii in ml.ml_iter(ml.ml_colon(1, ml.length(xother))):
            nodevec = ml.ml_set_cow(nodevec, ml.ml_get(node, ml.ml_get(xother, ii)), ii)
        checksign = ml.zeros(ml.length(xk), ml.ml_add(n, 1))
        checksign = ml.ml_set_cow(checksign, ml.ml_mtimes(ml.diag(ml.ml_power(ml.ml_neg(1), ml.ml_colon(ml.max(m, n), ml.ml_sub(ml.ml_add(ml.max(m, n), ml.length(xsupport)), 1)))), bet), ml.ml_colon(1, ml.length(xsupport)), ml.ML_COLON)
        signs = ml.sign(ml.ml_mtimes(ml.diag(nodevec), ml.ml_get(Dvals, xotherind, ml.ML_COLON)))
        checksign = ml.ml_set_cow(checksign, signs, ml.ml_colon(ml.ml_add(ml.length(xsupport), 1), ml.ml_end(checksign, 0, 2)), ml.ML_COLON)
        pos = ml.find(ml.ml_and(ml.ml_eq(ml.abs(ml.sum(ml.sign(checksign))), ml.ml_add(ml.ml_add(m, n), 2)), ml.ml_gt(ml.sum(ml.abs(Dvals)), 1e-7)))
        if ml.ml_bool(ml.isempty(pos)):
            xsupport = ml.ml_mrdivide(ml.ml_add(ml.ml_get(xk, ml.ml_colon(1, ml.ml_sub(ml.ml_end(xk, 0, 1), 1), 2)), ml.ml_get(xk, ml.ml_colon(2, ml.ml_end(xk, 0, 1), 2))), 2)
            xadd = ml.ml_mrdivide(ml.ml_add(ml.ml_get(xk, ml.ml_colon(2, ml.ml_sub(ml.ml_end(xk, 0, 1), 1), 2)), ml.ml_get(xk, ml.ml_colon(3, ml.ml_end(xk, 0, 1), 2))), 2)
            if ml.ml_bool(ml.ml_eq(ml.ismember(ml.ml_get(ml.ml_getfield(f, 'domain', False), 1), xk), 0)):
                xadd = ml.ml_vertcat(ml.ml_mrdivide(ml.ml_add(ml.ml_get(ml.ml_getfield(f, 'domain', False), 1), ml.ml_get(xk, 1)), 2), xadd)
            if ml.ml_bool(ml.ml_eq(ml.ismember(ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1)), xk), 0)):
                xadd = ml.ml_vertcat(ml.ml_mrdivide(ml.ml_add(ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1)), ml.ml_get(xk, ml.ml_end(xk, 0, 1))), 2), xadd)
            num = ml.abs(ml.ml_sub(ml.ml_add(ml.max(m, n), 1), ml.length(xsupport)))
            _out_0, _out_1 = ml.ml_call_nargout(2, leja, xadd, 1, num)
            xadd = _out_0
            if ml.ml_bool(ml.ml_ne(m, n)):
                xsupport = ml.ml_vertcat(xsupport, ml.ml_get(xadd, ml.ml_colon(1, ml.ml_sub(ml.ml_add(ml.max(m, n), 1), ml.length(xsupport)))))
            xsupport = ml.sort(xsupport, 'ascend')
            C = ml.ml_rdivide(1, ml.bsxfun(ml.ml_sub, xk, ml.ml_transpose(xsupport)))
            Delta = ml.zeros(1, ml.length(xk))
            for ii in ml.ml_iter(ml.ml_colon(1, ml.length(xk))):
                Delta = ml.ml_set_cow(Delta, ml.ml_neg(ml.exp(ml.ml_sub(ml.ml_mtimes(2, ml.sum(ml.log(ml.abs(ml.prod(ml.ml_sub(ml.ml_get(xk, ii), xsupport)))))), ml.sum(ml.log(ml.abs(ml.ml_sub(ml.ml_get(xk, ii), ml.ml_get(xk, ml.ml_horzcat(ml.ml_colon(1, ml.ml_sub(ii, 1)), ml.ml_colon(ml.ml_add(ii, 1), ml.ml_end(xk, 0, 1))))))))))), ii)
            Delta = ml.diag(Delta)
            DD = ml.eye(ml.size(C, 2))
            if ml.ml_bool(ml.ml_eq(m, n)):
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_mtimes(ml.sqrt(ml.abs(Delta)), C), 0)
                Q = _out_0
                R = _out_1
            elif ml.ml_bool(ml.ml_gt(m, n)):
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_mtimes(ml.ml_mtimes(ml.sqrt(ml.abs(Delta)), C), Qmn), 0)
                Q = _out_0
                R = _out_1
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_mtimes(ml.ml_mtimes(ml.sqrt(ml.abs(Delta)), C), Qmnall), 0)
                Qall = _out_0
                Rall = _out_1
            else:
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_mtimes(ml.sqrt(ml.abs(Delta)), C), 0)
                Q = _out_0
                R = _out_1
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_mtimes(ml.ml_mtimes(ml.sqrt(ml.abs(Delta)), C), Qmn), 0)
                Qpart = _out_0
                Rpart = _out_1
            S = ml.diag(ml.ml_power(ml.ml_neg(1), ml.ml_colon(0, ml.ml_sub(ml.length(xk), 1))))
            QSQ = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_ctranspose(Q), S), ml.diag(fk)), Q)
            QSQ = ml.ml_mrdivide(ml.ml_add(QSQ, ml.ml_ctranspose(QSQ)), 2)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.eig, ml.ml_neg(QSQ))
            VR = _out_0
            d = _out_1
            beta = ml.ml_mldivide(R, VR)
            if ml.ml_bool(ml.ml_eq(m, n)):
                alpha = ml.ml_mldivide(R, ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(ml.ml_ctranspose(Q)), ml.diag(fk)), Q), VR))
            elif ml.ml_bool(ml.ml_gt(m, n)):
                alpha = ml.ml_mtimes(Qmnall, ml.ml_mldivide(Rall, ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_ctranspose(Qall), ml.diag(ml.ml_neg(fk))), Q), VR)))
            else:
                alpha = ml.ml_mldivide(Rpart, ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_ctranspose(Qpart), ml.diag(ml.ml_neg(fk))), Q), VR))
            vt = ml.ml_vertcat(alpha, beta)
            if ml.ml_bool(ml.ml_le(m, n)):
                Dvals = ml.ml_mtimes(ml.ml_get(C, ml.ML_COLON, ml.ml_colon(1, ml.ml_add(n, 1))), ml.ml_mtimes(DD, ml.ml_get(vt, ml.ml_colon(ml.ml_add(ml.ml_add(m, 1), 1), ml.ml_end(vt, 0, 2)), ml.ML_COLON)))
            else:
                Dvals = ml.ml_mtimes(C, ml.ml_mtimes(Qmn, ml.ml_get(vt, ml.ml_colon(ml.ml_add(ml.ml_add(m, 1), 1), ml.ml_end(vt, 0, 2)), ml.ML_COLON)))
            node = (lambda xsupport=xsupport: (lambda z: ml.prod(ml.ml_sub(z, xsupport))))()
            nodevec = xk
            for ii in ml.ml_iter(ml.ml_colon(1, ml.length(xk))):
                nodevec = ml.ml_set_cow(nodevec, ml.ml_get(node, ml.ml_get(xk, ii)), ii)
            pos = ml.find(ml.ml_and(ml.ml_eq(ml.abs(ml.sum(ml.sign(ml.ml_mtimes(ml.diag(nodevec), Dvals)))), ml.ml_add(ml.ml_add(m, n), 2)), ml.ml_gt(ml.sum(ml.abs(Dvals)), 1e-4)))
            if ml.ml_bool(ml.isempty(pos)):
                if ml.ml_bool((ml.ml_bool(dialogFlag) and ml.ml_bool(ml.ml_not(silentFlag)))):
                    ml.disp('Trial interpolant too far from optimal...')
                interpSuccess = 0
                p = ml.ml_empty()
                q = ml.ml_empty()
                rh = ml.ml_empty()
                h = 1e-19
                wD = ml.ml_empty()
                wN = ml.ml_empty()
                return ml.ml_return_n(_nargout, p, q, rh, h, interpSuccess, xsupport, wN, wD)
            elif ml.ml_bool(ml.ml_gt(ml.length(pos), 1)):
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, ml.ml_sub(ml.abs(hpre), ml.diag(ml.abs(ml.ml_get(d, pos, pos)))))
                ix = _out_1
                pos = ml.ml_get(pos, ix)
        h = ml.ml_neg(ml.ml_get(d, pos, pos))
        if ml.ml_bool(ml.ml_le(m, n)):
            wD = ml.ml_get(vt, ml.ml_colon(ml.ml_add(m, 2), ml.ml_end(vt, 0, 2)), pos)
        else:
            wD = ml.ml_mtimes(Qmn, ml.ml_get(vt, ml.ml_colon(ml.ml_add(m, 2), ml.ml_end(vt, 0, 2)), pos))
        if ml.ml_bool(ml.ml_ge(m, n)):
            wN = ml.ml_get(vt, ml.ml_colon(1, ml.ml_add(m, 1)), pos)
        else:
            wN = ml.ml_mtimes(Qmn, ml.ml_get(vt, ml.ml_colon(1, ml.ml_add(m, 1)), pos))
        D = (lambda x: 0)
        N = (lambda x: 0)
        for ii in ml.ml_iter(ml.ml_colon(1, ml.length(xsupport))):
            D = (lambda D=D, ii=ii, wD=wD, xsupport=xsupport: (lambda x: ml.ml_add(ml.ml_get(D, x), ml.ml_rdivide(ml.ml_get(wD, ii), ml.ml_sub(x, ml.ml_get(xsupport, ii))))))()
            N = (lambda N=N, ii=ii, wN=wN, xsupport=xsupport: (lambda x: ml.ml_add(ml.ml_get(N, x), ml.ml_rdivide(ml.ml_get(wN, ii), ml.ml_sub(x, ml.ml_get(xsupport, ii))))))()
        D = (lambda D=D: (lambda x: ml.ml_neg(ml.ml_get(D, x))))()
        rh = (lambda D=D, N=N, wD=wD, wN=wN, xsupport=xsupport: (lambda zz: reval(zz, xsupport, N, D, wN, wD)))()
        interpSuccess = 1
        if ml.ml_bool(dialogFlag):
            x = chebpts(ml.ml_add(ml.ml_add(m, n), 1), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))))
            nodex = ml.zeros(ml.length(x), 1)
            for ii in ml.ml_iter(ml.ml_colon(1, ml.length(x))):
                nodex = ml.ml_set_cow(nodex, ml.ml_get(node, ml.ml_get(x, ii)), ii)
            qvals = ml.ml_times(nodex, ml.feval(D, x))
            pvals = ml.ml_times(nodex, ml.feval(N, x))
            for ii in ml.ml_iter(ml.ml_colon(1, ml.length(xsupport))):
                for jj in ml.ml_iter(ml.ml_colon(1, ml.length(x))):
                    if ml.ml_bool(ml.ml_eq(ml.ml_get(x, jj), ml.ml_get(xsupport, ii))):
                        nodei = 1.0
                        for kk in ml.ml_iter(ml.ml_colon(1, ml.length(xsupport))):
                            if ml.ml_bool(ml.ml_not(ml.ml_eq(kk, ii))):
                                nodei = ml.ml_mtimes(nodei, ml.ml_sub(ml.ml_get(x, jj), ml.ml_get(xsupport, kk)))
                        qvals = ml.ml_set_cow(qvals, ml.ml_mtimes(ml.ml_neg(nodei), ml.ml_get(wD, ii)), jj)
                        pvals = ml.ml_set_cow(pvals, ml.ml_mtimes(nodei, ml.ml_get(wN, ii)), jj)
            p = chebfun(pvals, ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))))
            q = chebfun(qvals, ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))))
            p = ml.ml_dispatch('simplify', p)
            q = ml.ml_dispatch('simplify', q)
        else:
            p = ml.ml_empty()
            q = ml.ml_empty()
        return ml.ml_return_n(_nargout, p, q, rh, h, interpSuccess, xsupport, wN, wD)

def reval(zz: Any = _UNSET, xsupport: Any = _UNSET, N: Any = _UNSET, D: Any = _UNSET, wN: Any = _UNSET, wD: Any = _UNSET) -> Any:
    r = ml.ml_empty()
    zv = ml.ml_get(zz, ml.ML_COLON)
    r = ml.ml_rdivide(ml.ml_get(N, zv), ml.ml_get(D, zv))
    ii = ml.find(ml.isnan(r))
    for jj in ml.ml_iter(ml.ml_colon(1, ml.length(ii))):
        if ml.ml_bool((ml.ml_bool(ml.isnan(ml.ml_get(zv, ml.ml_get(ii, jj)))) or ml.ml_bool(ml.ml_not(ml.any(ml.ml_eq(ml.ml_get(zv, ml.ml_get(ii, jj)), xsupport)))))):
            pass
        else:
            pos = ml.ml_eq(ml.ml_get(zv, ml.ml_get(ii, jj)), xsupport)
            r = ml.ml_set_cow(r, ml.ml_rdivide(ml.ml_neg(ml.ml_get(wN, pos)), ml.ml_get(wD, pos)), ml.ml_get(ii, jj))
    r = ml.reshape(r, ml.size(zz))
    return r

def leja(x: Any = _UNSET, startIndex: Any = _UNSET, nPts: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        xx = ml.ml_empty()
        pos = ml.ml_empty()
        p = ml.ml_empty()
        n = ml.length(x)
        p = ml.zeros(n, 1)
        pos = ml.zeros(nPts, 1)
        xx = ml.zeros(nPts, 1)
        xx = ml.ml_set_cow(xx, ml.ml_get(x, startIndex), 1)
        pos = ml.ml_set_cow(pos, startIndex, 1)
        for j in ml.ml_iter(ml.ml_colon(2, nPts)):
            for i in ml.ml_iter(ml.ml_colon(1, n)):
                p = ml.ml_set_cow(p, ml.sum(ml.log(ml.abs(ml.ml_sub(ml.ml_get(x, i), ml.ml_get(xx, ml.ml_colon(1, ml.ml_sub(j, 1))))))), i)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, p)
            pos = ml.ml_set_cow(pos, _out_1, j)
            xx = ml.ml_set_cow(xx, ml.ml_get(x, ml.ml_get(pos, j)), j)
        return ml.ml_return_n(_nargout, xx, pos)

def exchange(xk: Any = _UNSET, h: Any = _UNSET, method: Any = _UNSET, f: Any = _UNSET, fHandle: Any = _UNSET, p: Any = _UNSET, rh: Any = _UNSET, Npts: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        norme = ml.ml_empty()
        err_handle = ml.ml_empty()
        flag = ml.ml_empty()
        er = ml.ml_empty()
        es = ml.ml_empty()
        r = ml.ml_empty()
        s = ml.ml_empty()
        v = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(n, 0)):
            rh = (lambda p=p: (lambda x: ml.feval(p, x)))()
            rr = findExtrema(f, fHandle, rh, xk)
            err_handle = (lambda fHandle=fHandle, p=p: (lambda x: ml.ml_sub(ml.ml_get(fHandle, x), ml.feval(p, x))))()
        else:
            rr = findExtrema(f, fHandle, rh, xk)
            err_handle = (lambda fHandle=fHandle, rh=rh: (lambda x: ml.ml_sub(ml.ml_get(fHandle, x), ml.ml_get(rh, x))))()
        if ml.ml_bool(ml.ml_eq(method, 1)):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.feval(err_handle, rr)))
            pos = _out_1
            pos = ml.ml_get(pos, 1)
        else:
            pos = ml.find(ml.ml_ge(ml.abs(ml.ml_get(err_handle, rr)), ml.abs(h)))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, ml.ml_vertcat(ml.ml_get(rr, pos), xk))
        r = _out_0
        m = _out_1
        v = ml.ones(Npts, 1)
        v = ml.ml_set_cow(v, ml.ml_neg(1), ml.ml_colon(2, ml.ml_end(v, 0, 1), 2))
        er = ml.ml_vertcat(ml.feval(err_handle, ml.ml_get(rr, pos)), ml.ml_mtimes(v, h))
        er = ml.ml_get(er, m)
        repeated = ml.ml_eq(ml.diff(r), 0)
        r = ml.ml_set_cow(r, ml.ml_empty(), repeated)
        er = ml.ml_set_cow(er, ml.ml_empty(), repeated)
        s = ml.ml_get(r, 1)
        es = ml.ml_get(er, 1)
        for i in ml.ml_iter(ml.ml_colon(2, ml.length(r))):
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.sign(ml.ml_get(er, i)), ml.sign(ml.ml_get(es, ml.ml_end(es, 0, 1))))) and ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_get(er, i)), ml.abs(ml.ml_get(es, ml.ml_end(es, 0, 1))))))):
                s = ml.ml_set_cow(s, ml.ml_get(r, i), ml.ml_end(s, 0, 1))
                es = ml.ml_set_cow(es, ml.ml_get(er, i), ml.ml_end(es, 0, 1))
            elif ml.ml_bool(ml.ml_ne(ml.sign(ml.ml_get(er, i)), ml.sign(ml.ml_get(es, ml.ml_end(es, 0, 1))))):
                s = ml.ml_vertcat(s, ml.ml_get(r, i))
                es = ml.ml_vertcat(es, ml.ml_get(er, i))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(es))
        norme = _out_0
        index = _out_1
        d = ml.max(ml.ml_add(ml.ml_sub(index, Npts), 1), 1)
        if ml.ml_bool(ml.ml_le(Npts, ml.length(s))):
            xk = ml.ml_get(s, ml.ml_colon(d, ml.ml_sub(ml.ml_add(d, Npts), 1)))
            flag = 1
        else:
            xk = s
            flag = 0
        return ml.ml_return_n(_nargout, xk, norme, err_handle, flag)

def findExtrema(f: Any = _UNSET, fHandle: Any = _UNSET, rh: Any = _UNSET, xk: Any = _UNSET) -> Any:
    rts = ml.ml_empty()
    err_handle = (lambda fHandle=fHandle, rh=rh: (lambda x: ml.ml_sub(ml.ml_get(fHandle, x), ml.ml_get(rh, x))))()
    doms = ml.ml_transpose(ml.unique(ml.ml_vertcat(ml.ml_ctranspose(ml.ml_getfield(f, 'domain')), xk)))
    doms = ml.sort(doms, 'ascend')
    if ml.ml_bool(ml.isempty(xk)):
        sample_points = ml.linspace(ml.ml_get(ml.ml_getfield(f, 'domain', False), 1), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1)), 5000)
        scale_of_error = ml.norm(ml.ml_get(err_handle, sample_points), ml.inf)
        relTol = ml.ml_mtimes(1e-15, ml.ml_mrdivide(ml.ml_dispatch('vscale', f), scale_of_error))
        # command: warning off
        ml.warning('off')
        ek = chebfun((lambda err_handle=err_handle: (lambda x: ml.ml_get(err_handle, x)))(), ml.ml_getfield(f, 'domain'), 'eps', relTol, 'splitting', 'on')
        # command: warning on
        ml.warning('on')
        rts = ml.roots(ml.diff(ek), 'nobreaks')
    else:
        nn = ml.ml_mpower(2, 3)
        mid = ml.ml_mrdivide(ml.ml_add(ml.ml_get(doms, ml.ml_colon(1, ml.ml_sub(ml.ml_end(doms, 0, 1), 1))), ml.ml_get(doms, ml.ml_colon(2, ml.ml_end(doms, 0, 1)))), 2)
        rad = ml.ml_mrdivide(ml.ml_sub(ml.ml_get(doms, ml.ml_colon(2, ml.ml_end(doms, 0, 1))), ml.ml_get(doms, ml.ml_colon(1, ml.ml_sub(ml.ml_end(doms, 0, 1), 1)))), 2)
        xx = ml.ml_add(ml.ml_mtimes(ml.ones(ml.ml_add(nn, 1), 1), mid), ml.ml_mtimes(ml.cos(ml.ml_mrdivide(ml.ml_mtimes(ml.pi, ml.ml_transpose(ml.ml_colon(nn, 0, ml.ml_neg(1)))), nn)), rad))
        valerr = ml.ml_sub(ml.feval(f, xx), ml.ml_get(rh, xx))
        rts = ml.zeros(ml.ml_mtimes(5, ml.length(xk)), 1)
        pos = 1
        for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(ml.length(doms), 1))):
            rnow = rootsdiff(ml.ml_get(valerr, ml.ML_COLON, k), ml.ml_horzcat(ml.ml_get(doms, k), ml.ml_get(doms, ml.ml_add(k, 1))), err_handle)
            rts = ml.ml_set_cow(rts, rnow, ml.ml_colon(pos, ml.ml_sub(ml.ml_add(pos, ml.length(rnow)), 1)))
            pos = ml.ml_add(pos, ml.length(rnow))
        rts = ml.ml_set_cow(rts, ml.ml_empty(), ml.ml_colon(pos, ml.ml_end(rts, 0, 1)))
    rts = ml.unique(ml.ml_vertcat(ml.ml_ctranspose(ml.ml_getfield(f, 'domain')), rts))
    rts = ml.sort(rts, 'ascend')
    return rts

def findReference(f: Any = _UNSET, fHandle: Any = _UNSET, r: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, z: Any = _UNSET) -> Any:
    xk = ml.ml_empty()
    xk = findExtrema(f, fHandle, r, ml.sort(z, 'ascend'))
    if ml.ml_bool(ml.ml_gt(ml.length(xk), ml.ml_add(ml.ml_add(m, n), 2))):
        xkdiff = ml.diff(xk)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, xkdiff, 'descend')
        ix = _out_1
        xk = ml.ml_vertcat(ml.ml_get(xk, 1), ml.ml_get(xk, ml.ml_add(1, ml.ml_get(ix, ml.ml_colon(1, ml.ml_add(ml.ml_add(m, n), 1))))))
        xk = ml.sort(xk, 'ascend')
    elif ml.ml_bool(ml.ml_lt(ml.length(xk), ml.ml_add(ml.ml_add(m, n), 2))):
        xkdiff = ml.diff(xk)
        add = ml.ml_sub(ml.ml_add(ml.ml_add(m, n), 2), ml.length(xk))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, xkdiff, 'descend')
        ix = _out_1
        xk = ml.ml_vertcat(xk, ml.ml_mrdivide(ml.ml_add(ml.ml_get(xk, ml.ml_get(ix, ml.ml_colon(1, add))), ml.ml_get(xk, ml.ml_add(ml.ml_get(ix, ml.ml_colon(1, add)), 1))), 2))
        xk = ml.sort(xk, 'ascend')
    return xk

def doPlotIter(xo: Any = _UNSET, xk: Any = _UNSET, err_handle: Any = _UNSET, h: Any = _UNSET, dom: Any = _UNSET) -> Any:
    xxk = ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, ml.ml_end(dom, 0, 1)), 10000)
    ml.plot(xo, ml.ml_get(err_handle, xo), 'or', 'MarkerSize', 4)
    holdState = ml.ishold()
    # command: hold on
    ml.plot(xk, ml.ml_get(err_handle, xk), '*k', 'MarkerSize', 4)
    ml.plot(xxk, ml.ml_get(err_handle, xxk))
    ml.plot(xxk, ml.ml_mtimes(ml.ones(ml.size(xxk)), h), 'r')
    ml.plot(xxk, ml.ml_mtimes(ml.ml_neg(ml.ones(ml.size(xxk))), h), 'r')
    if ml.ml_bool(ml.ml_not(holdState)):
        # command: hold off
        pass
    ml.xlim(dom)
    err = ml.norm(ml.ml_get(err_handle, xk), 'inf')
    ml.ylim(ml.ml_mtimes(2, ml.ml_horzcat(ml.ml_neg(err), err)))
    ml.legend('Current Ref.', 'Next Ref.', 'Error')
    ml.drawnow()
    return None

def doDisplayIter(iter: Any = _UNSET, err: Any = _UNSET, h: Any = _UNSET, delta: Any = _UNSET, normf: Any = _UNSET, diffx: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET) -> Any:
    ml.disp(ml.ml_horzcat(ml.num2str(iter, '%3g'), '      ', ml.num2str(err, '%5.4e'), '      ', ml.num2str(ml.abs(h), '%5.4e'), '      ', ml.num2str(ml.ml_mrdivide(delta, normf), '%5.4e'), '      ', ml.num2str(diffx, '%5.4e'), '    ', ml.num2str(m, '%4g'), '  ', ml.num2str(n, '%4g')))
    return None

def pwiselin(xd: Any = _UNSET, yd: Any = _UNSET, ni: Any = _UNSET, xi: Any = _UNSET) -> Any:
    yi = ml.ml_empty()
    k = ml.ml_empty()
    nd = ml.length(xd)
    xd = ml.ml_get(xd, ml.ML_COLON)
    yd = ml.ml_get(yd, ml.ML_COLON)
    xi = ml.ml_get(xi, ml.ML_COLON)
    if ml.ml_bool(ml.ml_eq(nd, 1)):
        yi = ml.ml_set_cow(yi, yd, ml.ml_colon(1, ni), 1)
        return yi
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, histcounts, xi, xd)
    k = _out_2
    k = ml.ml_set_cow(k, 1, ml.ml_eq(k, 0))
    k = ml.ml_set_cow(k, ml.ml_sub(nd, 1), ml.ml_eq(k, nd))
    t = ml.ml_rdivide(ml.ml_sub(xi, ml.ml_get(xd, k, 1)), ml.ml_sub(ml.ml_get(xd, ml.ml_add(k, 1), 1), ml.ml_get(xd, k, 1)))
    yi = ml.ml_add(ml.ml_times(ml.ml_sub(1, t), ml.ml_get(yd, k)), ml.ml_times(t, ml.ml_get(yd, ml.ml_add(k, 1))))
    return yi
    return yi

def refGen(f: Any = _UNSET, xk: Any = _UNSET, n: Any = _UNSET, symType: Any = _UNSET) -> Any:
    nxk = ml.ml_empty()
    xx = ml.linspace(ml.ml_neg(1), 1, ml.length(xk))
    if ml.ml_bool(ml.ml_eq(symType, 0)):
        nxk = pwiselin(xx, xk, n, ml.linspace(ml.ml_neg(1), 1, n))
    elif ml.ml_bool(ml.ml_eq(symType, 1)):
        halfSize = ml.ml_mrdivide(ml.length(xx), 2)
        halfn = ml.ml_mrdivide(n, 2)
        if ml.ml_bool(ml.ml_eq(ml.ml_get(xk, 1), ml.ml_get(ml.ml_getfield(f, 'domain', False), 1))):
            nxk = pwiselin(ml.ml_get(xx, ml.ml_colon(ml.ml_add(halfSize, 1), ml.ml_end(xx, 0, 1))), ml.ml_get(xk, ml.ml_colon(ml.ml_add(halfSize, 1), ml.ml_end(xk, 0, 1))), halfn, ml.linspace(ml.ml_get(xx, ml.ml_add(halfSize, 1)), ml.ml_get(xx, ml.ml_end(xx, 0, 1)), halfn))
            nxk = ml.ml_vertcat(nxk, ml.ml_neg(ml.ml_get(nxk, ml.ml_colon(2, ml.ml_end(nxk, 0, 1)))), ml.ml_get(ml.ml_getfield(f, 'domain', False), 1))
            nxk = ml.sort(nxk, 'ascend')
        elif ml.ml_bool(ml.ml_eq(ml.ml_get(xk, ml.ml_end(xk, 0, 1)), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1)))):
            nxk = pwiselin(ml.ml_get(xx, ml.ml_colon(1, halfSize)), ml.ml_get(xk, ml.ml_colon(1, halfSize)), halfn, ml.linspace(ml.ml_get(xx, 1), ml.ml_get(xx, halfSize), halfn))
            nxk = ml.ml_vertcat(nxk, ml.ml_neg(ml.ml_get(nxk, ml.ml_colon(1, ml.ml_sub(ml.ml_end(nxk, 0, 1), 1)))), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1)))
            nxk = ml.sort(nxk, 'ascend')
        else:
            nxk = pwiselin(xx, xk, n, ml.linspace(ml.ml_neg(1), 1, n))
    else:
        halfSize = ml.ml_mrdivide(ml.ml_sub(ml.length(xx), 1), 2)
        halfn = ml.ml_mrdivide(ml.ml_sub(n, 1), 2)
        if ml.ml_bool(ml.ml_eq(ml.ml_get(xk, 1), ml.ml_get(ml.ml_getfield(f, 'domain', False), 1))):
            nxk = pwiselin(ml.ml_get(xx, ml.ml_colon(ml.ml_add(halfSize, 2), ml.ml_end(xx, 0, 1))), ml.ml_get(xk, ml.ml_colon(ml.ml_add(halfSize, 2), ml.ml_end(xk, 0, 1))), halfn, ml.linspace(ml.ml_get(xx, ml.ml_add(halfSize, 2)), ml.ml_get(xx, ml.ml_end(xx, 0, 1)), halfn))
            nxk = ml.ml_vertcat(nxk, ml.ml_neg(ml.ml_get(nxk, ml.ml_colon(1, ml.ml_end(nxk, 0, 1)))), ml.ml_get(ml.ml_getfield(f, 'domain', False), 1))
            nxk = ml.sort(nxk, 'ascend')
        elif ml.ml_bool(ml.ml_eq(ml.ml_get(xk, ml.ml_end(xk, 0, 1)), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1)))):
            nxk = pwiselin(ml.ml_get(xx, ml.ml_colon(1, ml.ml_add(halfSize, 1))), ml.ml_get(xk, ml.ml_colon(1, ml.ml_add(halfSize, 1))), halfn, ml.linspace(ml.ml_get(xx, 1), ml.ml_get(xx, ml.ml_add(halfSize, 1)), halfn))
            nxk = ml.ml_vertcat(nxk, ml.ml_neg(ml.ml_get(nxk, ml.ml_colon(1, ml.ml_end(nxk, 0, 1)))), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1)))
            nxk = ml.sort(nxk, 'ascend')
        else:
            nxk = pwiselin(xx, xk, n, ml.linspace(ml.ml_neg(1), 1, n))
    return nxk

def aaamn_lawson(F: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (F,) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if F is not _UNSET:
            F = ml.ml_copy(F)
        r = ml.ml_empty()
        pol = ml.ml_empty()
        res = ml.ml_empty()
        zer = ml.ml_empty()
        z = ml.ml_empty()
        Z = ml.ml_empty()
        f = ml.ml_empty()
        w = ml.ml_empty()
        wf = ml.ml_empty()
        errvec = ml.ml_empty()
        p = ml.ml_empty()
        q = ml.ml_empty()
        B = ml.ml_empty()
        J = ml.ml_empty()
        R = ml.ml_empty()
        nodex = ml.ml_empty()
        _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6, _out_7 = ml.ml_call_nargout(8, parseInputslawson, F, *(varargin[0] if varargin else ()))
        F = _out_0
        Z = _out_1
        m = _out_2
        n = _out_3
        Lawsoniter = _out_4
        tolLawson = _out_5
        doplot = _out_6
        tol = _out_7
        M = ml.length(Z)
        mmax = ml.ml_add(m, 1)
        nmax = ml.ml_add(n, 1)
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 6)) or ml.ml_bool(ml.isempty(Lawsoniter)))):
            Lawsoniter = ml.max(ml.ml_horzcat(5, ml.min(ml.ml_horzcat(20, mmax, nmax))))
        if ml.ml_bool(ml.ml_not(ml.isfloat(F))):
            F = ml.feval(F, Z)
        Z = ml.ml_get(Z, ml.ML_COLON)
        F = ml.ml_get(F, ml.ML_COLON)
        SF = ml.spdiags(F, 0, M, M)
        J = ml.ml_colon(1, M)
        z = ml.ml_empty()
        f = ml.ml_empty()
        C = ml.ml_empty()
        errvec = ml.ml_empty()
        R = ml.mean(F)
        for mn in ml.ml_iter(ml.ml_colon(1, ml.max(mmax, nmax))):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.ml_sub(F, R)))
            j = _out_1
            z = ml.ml_vertcat(z, ml.ml_get(Z, j))
            f = ml.ml_vertcat(f, ml.ml_get(F, j))
            J = ml.ml_set_cow(J, ml.ml_empty(), ml.ml_eq(J, j))
            C = ml.ml_horzcat(C, ml.ml_rdivide(1, ml.ml_sub(Z, ml.ml_get(Z, j))))
            Sf = ml.diag(f)
            A = ml.ml_sub(ml.ml_mtimes(SF, C), ml.ml_mtimes(C, Sf))
            if ml.ml_bool(ml.ml_gt(mn, ml.min(nmax, mmax))):
                if ml.ml_bool(ml.ml_lt(mmax, nmax)):
                    q = ml.ml_get(f, ml.ML_COLON)
                else:
                    q = ml.ones(ml.length(z), 1)
                Q = orthspace(z, ml.ml_sub(mn, ml.min(mmax, nmax)), q)
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, ml.ml_mtimes(ml.ml_get(A, J, ml.ML_COLON), Q), 0)
                V = _out_2
                w = ml.ml_mtimes(Q, ml.ml_get(V, ml.ML_COLON, ml.ml_end(V, 1, 2)))
            else:
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, ml.ml_get(A, J, ml.ML_COLON), 0)
                V = _out_2
                w = ml.ml_get(V, ml.ML_COLON, mn)
            wf = ml.ml_times(w, f)
            N = ml.ml_mtimes(C, ml.ml_times(w, f))
            D = ml.ml_mtimes(C, w)
            R = F
            R = ml.ml_set_cow(R, ml.ml_rdivide(ml.ml_get(N, J), ml.ml_get(D, J)), J)
            err = ml.norm(ml.ml_sub(F, R), ml.inf)
            errvec = ml.ml_vertcat(errvec, err)
            if ml.ml_bool(ml.ml_lt(err, ml.ml_mtimes(tol, ml.norm(F, ml.inf)))):
                break
        r = (lambda f=f, w=w, z=z: (lambda zz: ml.feval(rrint, zz, z, w, f)))()
        Rori = R
        wei = ml.ones(ml.length(J), 1)
        nrmbest = ml.inf
        if ml.ml_bool(ml.ml_gt(mn, ml.min(nmax, mmax))):
            if ml.ml_bool(ml.ml_gt(mn, nmax)):
                A = ml.ml_horzcat(ml.ml_mtimes(ml.ml_mtimes(SF, C), Q), ml.ml_neg(C))
            else:
                q = ml.ones(ml.length(z), 1)
                Q = orthspace(z, ml.ml_sub(mn, ml.min(mmax, nmax)), q)
                A = ml.ml_horzcat(ml.ml_mtimes(SF, C), ml.ml_mtimes(ml.ml_neg(C), Q))
        else:
            A = ml.ml_horzcat(ml.ml_mtimes(SF, C), ml.ml_neg(C))
        rate = 1
        nrmincreased = 0
        for it in ml.ml_iter(ml.ml_colon(1, Lawsoniter)):
            weiold = wei
            wei = ml.ml_times(wei, ml.ml_power(ml.abs(ml.ml_sub(ml.ml_get(F, J), ml.ml_get(R, J))), rate))
            wei = ml.ml_mrdivide(wei, ml.sum(wei))
            if ml.ml_bool(ml.ml_lt(ml.ml_mrdivide(ml.norm(ml.ml_sub(weiold, wei)), ml.norm(wei)), tolLawson)):
                break
            D = ml.spdiags(ml.sqrt(wei), 0, ml.length(wei), ml.length(wei))
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, ml.ml_mtimes(D, ml.ml_get(A, J, ml.ML_COLON)), 0)
            V = _out_2
            if ml.ml_bool(ml.ml_gt(mn, ml.min(nmax, mmax))):
                if ml.ml_bool(ml.ml_gt(mn, nmax)):
                    w = ml.ml_mtimes(Q, ml.ml_get(V, ml.ml_colon(1, nmax), ml.ml_end(V, 1, 2)))
                    wf = ml.ml_get(V, ml.ml_colon(ml.ml_add(nmax, 1), ml.ml_end(V, 0, 2)), ml.ml_end(V, 1, 2))
                else:
                    w = ml.ml_get(V, ml.ml_colon(1, nmax), ml.ml_end(V, 1, 2))
                    wf = ml.ml_mtimes(Q, ml.ml_get(V, ml.ml_colon(ml.ml_add(nmax, 1), ml.ml_end(V, 0, 2)), ml.ml_end(V, 1, 2)))
            else:
                w = ml.ml_get(V, ml.ml_colon(1, mn), ml.ml_end(V, 1, 2))
                wf = ml.ml_get(V, ml.ml_colon(ml.ml_add(mn, 1), ml.ml_mtimes(2, mn)), ml.ml_end(V, 1, 2))
            f = ml.ml_rdivide(wf, w)
            N = ml.ml_mtimes(C, wf)
            D = ml.ml_mtimes(C, w)
            R = F
            R = ml.ml_set_cow(R, ml.ml_rdivide(ml.ml_get(N, J), ml.ml_get(D, J)), J)
            err = ml.norm(ml.ml_sub(F, R), ml.inf)
            errvec = ml.ml_vertcat(errvec, err)
            if ml.ml_bool(ml.ml_lt(err, nrmbest)):
                nrmbest = ml.norm(ml.ml_sub(F, R), 'inf')
                weibest = wei
                r = (lambda f=f, w=w, wf=wf, z=z: (lambda zz: ml.feval(rrab, zz, z, w, wf, f)))()
            else:
                nrmincreased = ml.ml_add(nrmincreased, 1)
            if ml.ml_bool(ml.ml_ge(nrmincreased, 3)):
                rate = ml.max(ml.ml_mrdivide(rate, 2), 0.01)
                if ml.ml_bool(doplot):
                    ml.warning(ml.ml_horzcat('Lawson rate made conservative to ', ml.num2str(rate)))
                nrmincreased = 0
            if ml.ml_bool(doplot):
                ml.subplot(2, 1, 1)
                ml.plot(Z, ml.ml_sub(F, Rori), 'r.', 'markersize', 8)
                ml.title('AAA error')
                # command: grid on
                # command: hold on
                if ml.ml_bool(ml.exist('hh', 'var')):
                    ml.set(hh, 'color', ml.ml_mtimes(0.8, ml.ml_horzcat(1, 1, 1)))
                ml.subplot(2, 1, 2)
                ml.title('AAA-Lawson error')
                hh = ml.plot(Z, ml.ml_sub(F, R), 'k.', 'markersize', 8)
                # command: grid on
                # command: hold on
                h2 = ml.plot(z, ml.ml_mtimes(0, z), 'm.', 'markersize', 12)
                ml.ylim(ml.ml_mtimes(err, ml.ml_horzcat(ml.ml_neg(1), 1)))
                ml.drawnow()
                shg
                if ml.ml_bool(ml.ml_eq(it, Lawsoniter)):
                    ml.plot(Z, ml.ml_sub(F, ml.ml_get(r, Z)), 'b.', 'markersize', 10)
        B = ml.eye(ml.ml_add(mn, 1))
        B = ml.ml_set_cow(B, 0, 1, 1)
        E = ml.ml_vertcat(ml.ml_horzcat(0, ml.ml_transpose(wf)), ml.ml_horzcat(ml.ones(mn, 1), ml.diag(z)))
        zer = ml.eig(E, B)
        zer = ml.ml_get(zer, ml.ml_not(ml.isinf(zer)))
        E = ml.ml_vertcat(ml.ml_horzcat(0, ml.ml_transpose(w)), ml.ml_horzcat(ml.ones(mn, 1), ml.diag(z)))
        pol = ml.eig(E, B)
        pol = ml.ml_get(pol, ml.ml_not(ml.isinf(pol)))
        dz = ml.ml_mtimes(1e-5, ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2j, ml.pi), ml.ml_colon(1, 4)), 4)))
        res = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_get(r, ml.bsxfun(ml.ml_add, pol, dz)), ml.ml_transpose(dz)), 4)
        if ml.ml_bool(ml.ml_gt(_nargout, 8)):
            D = (lambda x: 0)
            N = (lambda x: 0)
            for ii in ml.ml_iter(ml.ml_colon(1, ml.length(z))):
                D = (lambda D=D, ii=ii, w=w, z=z: (lambda x: ml.ml_add(ml.ml_get(D, x), ml.ml_rdivide(ml.ml_get(w, ii), ml.ml_sub(x, ml.ml_get(z, ii))))))()
                N = (lambda N=N, ii=ii, wf=wf, z=z: (lambda x: ml.ml_add(ml.ml_get(N, x), ml.ml_rdivide(ml.ml_get(wf, ii), ml.ml_sub(x, ml.ml_get(z, ii))))))()
            dom = ml.ml_horzcat(ml.min(ml.real(Z)), ml.max(ml.real(Z)))
            x = chebpts(ml.ml_add(ml.ml_add(mmax, nmax), 1), dom)
            node = (lambda z=z: (lambda x: ml.prod(ml.ml_sub(x, z))))()
            nodex = ml.zeros(ml.length(x), 1)
            for ii in ml.ml_iter(ml.ml_colon(1, ml.length(x))):
                nodex = ml.ml_set_cow(nodex, ml.ml_get(node, ml.ml_get(x, ii)), ii)
            qvals = ml.ml_times(nodex, ml.feval(D, x))
            pvals = ml.ml_times(nodex, ml.feval(N, x))
            p = chebfun(pvals, dom)
            q = chebfun(qvals, dom)
        return ml.ml_return_n(_nargout, r, pol, res, zer, z, Z, f, w, wf, errvec, p, q)

def parseInputslawson(F: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        Z = _UNSET
        m = _UNSET
        n = ml.ml_empty()
        Lawsoniter = ml.ml_empty()
        tolLawson = ml.ml_empty()
        doplot = ml.ml_empty()
        tol = ml.ml_empty()
        if ml.ml_bool(ml.isempty(F)):
            ml.error('CHEBFUN:aaamn_lawson:emptyF', 'No function given.')
        elif ml.ml_bool(ml.isa(F, 'chebfun')):
            if ml.ml_bool(ml.ml_ne(ml.size(F, 2), 1)):
                ml.error('CHEBFUN:aaamn_lawson:nColF', 'Input chebfun must have one column.')
        if ml.ml_bool(ml.isa(F, 'chebfun')):
            dom = ml.ml_get(ml.ml_getfield(F, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(F, 'domain', False), 0, 1)))
        else:
            dom = ml.ml_horzcat(ml.ml_neg(1), 1)
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(varargin))) and ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, 1))))):
            if ml.ml_bool(ml.ml_gt(ml.length(ml.ml_cell_get(varargin, 1)), 2)):
                Z = ml.ml_cell_get(varargin, 1)
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), 1)
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(varargin))) and ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, 1))))):
            if ml.ml_bool(ml.ml_gt(ml.length(ml.ml_cell_get(varargin, 1)), 1)):
                mn = ml.ml_cell_get(varargin, 1)
                m = ml.ml_get(mn, 1)
                n = ml.ml_get(mn, 2)
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), 1)
            elif ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, 2))):
                m = ml.ml_cell_get(varargin, 1)
                n = ml.ml_cell_get(varargin, 2)
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_horzcat(1, 2))
            else:
                m = ml.ml_cell_get(varargin, 1)
                n = m
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), 1)
        if ml.ml_bool(ml.ml_not(ml.exist('m', 'var'))):
            ml.warning(ml.ml_horzcat('CHEBFUN:aaamn_lawson: type (m,n) not specified,', ' default to (10,10)'))
            m = 10
            n = 10
        tolLawson = 1e-5
        tol = 1e-15
        Lawsoniter = ml.max(ml.ml_horzcat(5, ml.min(ml.ml_horzcat(20, m, n))))
        doplot = 0
        while ml.ml_bool(ml.ml_not(ml.isempty(varargin))):
            if ml.ml_bool((ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'tol', 3)) or ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'tolLawson', 3)))):
                if ml.ml_bool((ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, 2))) and ml.ml_bool(ml.isequal(ml.size(ml.ml_cell_get(varargin, 2)), ml.ml_horzcat(1, 1))))):
                    tolLawson = ml.ml_cell_get(varargin, 2)
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_horzcat(1, 2))
            elif ml.ml_bool((ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'iter', 4)) or ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'maxit', 5)))):
                if ml.ml_bool((ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, 2))) and ml.ml_bool(ml.isequal(ml.size(ml.ml_cell_get(varargin, 2)), ml.ml_horzcat(1, 1))))):
                    Lawsoniter = ml.ml_cell_get(varargin, 2)
                else:
                    ml.warning(ml.ml_horzcat('CHEBFUN:aaamn_lawson:iter unspecified,', ' use default itermax ', ml.num2str(Lawsoniter)))
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_horzcat(1, 2))
            elif ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'dom', 3)):
                if ml.ml_bool((ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, 2))) and ml.ml_bool(ml.isequal(ml.size(ml.ml_cell_get(varargin, 2)), ml.ml_horzcat(1, 2))))):
                    dom = ml.ml_cell_get(varargin, 2)
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_horzcat(1, 2))
                if ml.ml_bool(ml.isa(F, 'chebfun')):
                    if ml.ml_bool(ml.ml_not(ml.isequal(dom, ml.ml_get(ml.ml_getfield(F, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(F, 'domain', False), 0, 1)))))):
                        ml.warning('CHEBFUN:aaamn_lawson:dom', ml.ml_horzcat('Given domain does not match the domain ', 'of the chebfun.\\n', 'Results may be inaccurate.'))
            elif ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'plot', 4)):
                if ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, 2))):
                    doplot = ml.ml_cell_get(varargin, 2)
                elif ml.ml_bool((ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 2), 'true', 4)) or ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 2), 'on', 2)))):
                    doplot = 1
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_horzcat(1, 2))
            else:
                ml.error('CHEBFUN:aaamn_lawson:UnknownArg', 'Argument unknown.')
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.exist('Z', 'var'))) and ml.ml_bool(ml.isfloat(F)))):
            Z = ml.ml_transpose(ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, 2), ml.length(F)))
        if ml.ml_bool(ml.exist('Z', 'var')):
            Z = ml.ml_get(Z, ml.ML_COLON)
            M = ml.length(Z)
            if ml.ml_bool((ml.ml_bool(ml.isa(F, 'function_handle')) or ml.ml_bool(ml.isa(F, 'chebfun')))):
                F = ml.ml_get(F, Z)
            elif ml.ml_bool(ml.isnumeric(F)):
                F = ml.ml_get(F, ml.ML_COLON)
                if ml.ml_bool(ml.ml_ne(ml.length(F), M)):
                    ml.error('CHEBFUN:aaamn_lawson:lengthFZ', 'Inputs F and Z must have the same length.')
            else:
                ml.error('CHEBFUN:aaamn_lawson:UnknownF', 'Input for F not recognized.')
        else:
            Z = ml.ml_transpose(ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, ml.ml_end(dom, 0, 1)), 4000))
        return ml.ml_return_n(_nargout, F, Z, m, n, Lawsoniter, tolLawson, doplot, tol)

def rrint(zz: Any = _UNSET, z: Any = _UNSET, w: Any = _UNSET, f: Any = _UNSET) -> Any:
    r = ml.ml_empty()
    zv = ml.ml_get(zz, ml.ML_COLON)
    CC = ml.ml_rdivide(1, ml.bsxfun(ml.ml_sub, zv, ml.ml_transpose(z)))
    r = ml.ml_rdivide(ml.ml_mtimes(CC, ml.ml_times(w, f)), ml.ml_mtimes(CC, w))
    ii = ml.find(ml.isnan(r))
    for j in ml.ml_iter(ml.ml_colon(1, ml.length(ii))):
        r = ml.ml_set_cow(r, ml.ml_get(f, ml.find(ml.ml_eq(ml.ml_get(zv, ml.ml_get(ii, j)), z))), ml.ml_get(ii, j))
    r = ml.reshape(r, ml.size(zz))
    return r

def rrab(zz: Any = _UNSET, z: Any = _UNSET, w: Any = _UNSET, wf: Any = _UNSET, f: Any = _UNSET) -> Any:
    r = ml.ml_empty()
    zv = ml.ml_get(zz, ml.ML_COLON)
    CC = ml.ml_rdivide(1, ml.bsxfun(ml.ml_sub, zv, ml.ml_transpose(z)))
    r = ml.ml_rdivide(ml.ml_mtimes(CC, wf), ml.ml_mtimes(CC, w))
    ii = ml.find(ml.isnan(r))
    for j in ml.ml_iter(ml.ml_colon(1, ml.length(ii))):
        r = ml.ml_set_cow(r, ml.ml_get(f, ml.find(ml.ml_eq(ml.ml_get(zv, ml.ml_get(ii, j)), z))), ml.ml_get(ii, j))
    r = ml.reshape(r, ml.size(zz))
    return r

def orthspace(z: Any = _UNSET, dim: Any = _UNSET, q: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (z, dim, q) if _a is not _UNSET])
    Q = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(dim, 0)):
        Q = ml.eye(ml.length(z))
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        q = ml.ones(ml.length(z), 1)
    Q = ml.ml_mrdivide(q, ml.norm(q))
    for ii in ml.ml_iter(ml.ml_colon(2, dim)):
        Qtmp = ml.ml_mtimes(ml.diag(z), ml.ml_get(Q, ml.ML_COLON, ml.ml_end(Q, 1, 2)))
        Qtmp = ml.ml_sub(Qtmp, ml.ml_mtimes(Q, ml.ml_mtimes(ml.ml_ctranspose(Q), Qtmp)))
        Qtmp = ml.ml_sub(Qtmp, ml.ml_mtimes(Q, ml.ml_mtimes(ml.ml_ctranspose(Q), Qtmp)))
        Qtmp = ml.ml_mrdivide(Qtmp, ml.norm(Qtmp))
        Q = ml.ml_horzcat(Q, Qtmp)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, Q)
    Q = _out_0
    Q = ml.conj(ml.ml_get(Q, ml.ML_COLON, ml.ml_colon(ml.ml_add(dim, 1), ml.ml_end(Q, 1, 2))))
    return Q

def rootsdiff(vals: Any = _UNSET, dom: Any = _UNSET, err_handle: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (vals, dom, err_handle) if _a is not _UNSET])
    r = ml.ml_empty()
    C = ml.ml_empty()
    cU = ml.ml_empty()
    cc = ml.ml_empty()
    if ml.ml_bool(ml.ml_le(ml.length(vals), 1)):
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            n = ml.ml_mpower(2, 5)
        xx = chebpts(ml.ml_add(n, 1), dom)
        vals = ml.ml_get(vals, xx)
    else:
        n = ml.ml_sub(ml.size(vals, 1), 1)
    tol = 1e-3
    c = 1
    while ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_mrdivide(ml.ml_get(c, ml.ml_end(c, 0, 1)), ml.ml_get(c, 1))), tol)) and ml.ml_bool(ml.ml_le(n, ml.ml_mpower(2, 6))))):
        cc = ml.ml_mrdivide(ml.fft(ml.ml_vertcat(ml.ml_get(vals, ml.ml_colon(ml.ml_end(vals, 0, 1), 1, ml.ml_neg(1))), ml.ml_get(vals, ml.ml_colon(2, ml.ml_sub(ml.ml_end(vals, 0, 1), 1))))), n)
        cc = ml.ml_set_cow(cc, ml.ml_mrdivide(ml.ml_get(cc, 1), 2), 1)
        c = ml.real(ml.ml_get(cc, ml.ml_colon(1, ml.ml_add(n, 1))))
        cU = ml.ml_times(ml.ml_get(c, ml.ml_colon(2, ml.ml_end(c, 0, 1))), ml.ml_transpose(ml.ml_colon(1, ml.ml_sub(ml.length(c), 1))))
        len_ = ml.max(ml.find(ml.ml_gt(ml.ml_mrdivide(ml.abs(cU), ml.norm(cU)), 1e-14)))
        cU = ml.flipud(ml.ml_get(cU, ml.ml_colon(1, len_)))
        if ml.ml_bool(ml.ml_le(ml.length(cU), 1)):
            r = ml.ml_empty()
            return r
        if ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_mrdivide(ml.ml_get(c, ml.ml_end(c, 0, 1)), ml.ml_get(c, 1))), tol)):
            n = ml.ml_mtimes(2, n)
            vals = ml.feval(err_handle, ml.ml_add(ml.ml_mrdivide(ml.ml_add(ml.ml_get(dom, 1), ml.ml_get(dom, ml.ml_end(dom, 0, 1))), 2), ml.ml_mrdivide(ml.ml_mtimes(ml.cos(ml.ml_mrdivide(ml.ml_mtimes(ml.pi, ml.ml_transpose(ml.ml_colon(n, 0, ml.ml_neg(1)))), n)), ml.ml_sub(ml.ml_get(dom, ml.ml_end(dom, 0, 1)), ml.ml_get(dom, 1))), 2)))
    if ml.ml_bool(ml.ml_le(ml.length(cU), 1)):
        r = ml.ml_empty()
        return r
    if ml.ml_bool(ml.ml_eq(ml.length(cU), 2)):
        ei = ml.ml_mrdivide(ml.ml_neg(ml.ml_get(cU, 2)), ml.ml_mtimes(2, ml.ml_get(cU, 1)))
        ei = ml.ml_get(ei, ml.ml_le(ml.abs(ei), ml.ml_add(1, 1e-7)))
    else:
        oh = ml.ml_mrdivide(ml.ones(ml.ml_sub(len_, 2), 1), 2)
        C = ml.ml_add(ml.diag(oh, 1), ml.diag(oh, ml.ml_neg(1)))
        cU = ml.ml_mrdivide(ml.ml_mrdivide(ml.ml_neg(ml.ml_get(cU, ml.ml_colon(2, ml.ml_end(cU, 0, 1)))), ml.ml_get(cU, 1)), 2)
        cU = ml.ml_set_cow(cU, ml.ml_add(ml.ml_get(cU, 2), 0.5), 2)
        C = ml.ml_set_cow(C, ml.ml_transpose(cU), 1, ml.ML_COLON)
        ei = ml.eig(C)
        ei = ml.real(ml.ml_get(ei, ml.ml_and(ml.ml_lt(ml.abs(ml.imag(ei)), 1e-5), ml.ml_le(ml.abs(ei), ml.ml_add(1, 1e-7)))))
    r = ml.ml_add(ml.ml_mrdivide(ml.ml_add(ml.ml_get(dom, 1), ml.ml_get(dom, 2)), 2), ml.ml_mrdivide(ml.ml_mtimes(ei, ml.ml_sub(ml.ml_get(dom, 2), ml.ml_get(dom, 1))), 2))
    return r

def pzeros(zj: Any = _UNSET, alpha: Any = _UNSET, beta: Any = _UNSET, rh: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        zer = ml.ml_empty()
        pol = ml.ml_empty()
        B = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(n, 0)) or ml.ml_bool(ml.isempty(beta)))):
            pol = ml.ml_empty()
        else:
            l = ml.length(beta)
            B = ml.eye(ml.ml_add(l, 1))
            B = ml.ml_set_cow(B, 0, 1, 1)
            E = ml.ml_vertcat(ml.ml_horzcat(0, ml.ml_transpose(beta)), ml.ml_horzcat(ml.ones(l, 1), ml.diag(zj)))
            pol = ml.eig(E, B)
            pol = ml.ml_get(pol, ml.ml_not(ml.isinf(pol)))
            rad = 1e-5
            if ml.ml_bool(ml.ml_gt(ml.ml_sub(l, 1), n)):
                dz = ml.ml_mtimes(rad, ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2j, ml.pi), ml.ml_colon(1, 4)), 4)))
                res = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_get(rh, ml.bsxfun(ml.ml_add, pol, dz)), ml.ml_transpose(dz)), 4)
                ix = ml.find(ml.ml_gt(ml.abs(res), 1e-10))
                pol = ml.ml_get(pol, ix)
                zerBern = ml.ml_add(ml.abs(ml.ml_sub(pol, ml.ml_get(dom, 1))), ml.abs(ml.ml_sub(pol, ml.ml_get(dom, 2))))
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, zerBern, 'ascend')
                ix = _out_1
                pol = ml.ml_get(pol, ml.ml_get(ix, ml.ml_colon(1, ml.min(n, ml.ml_end(ix, 0, 1)))))
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(m, 0)) and ml.ml_bool(ml.isempty(alpha)))):
            zer = ml.ml_empty()
        else:
            l = ml.length(alpha)
            B = ml.eye(ml.ml_add(l, 1))
            B = ml.ml_set_cow(B, 0, 1, 1)
            E = ml.ml_vertcat(ml.ml_horzcat(0, ml.ml_transpose(alpha)), ml.ml_horzcat(ml.ones(l, 1), ml.diag(zj)))
            zer = ml.eig(E, B)
            zer = ml.ml_get(zer, ml.ml_not(ml.isinf(zer)))
            if ml.ml_bool(ml.ml_gt(ml.ml_sub(l, 1), m)):
                rad = 1e-5
                dz = ml.ml_mtimes(rad, ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2j, ml.pi), ml.ml_colon(1, 4)), 4)))
                deriv = ml.sum(ml.abs(ml.ml_rdivide(ml.bsxfun(ml.ml_sub, ml.ml_get(rh, zer), ml.ml_get(rh, dz)), ml.bsxfun(ml.ml_sub, zer, dz))), 2)
                deriv = ml.ml_mrdivide(deriv, 4)
                ix = ml.find(ml.ml_gt(ml.abs(deriv), 1e-10))
                zer = ml.ml_get(zer, ix)
                zerBern = ml.ml_add(ml.abs(ml.ml_sub(zer, ml.ml_get(dom, 1))), ml.abs(ml.ml_sub(zer, ml.ml_get(dom, 2))))
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, zerBern, 'ascend')
                ix = _out_1
                zer = ml.ml_get(zer, ml.ml_get(ix, ml.ml_colon(1, ml.min(m, ml.ml_end(ix, 0, 1)))))
        return ml.ml_return_n(_nargout, zer, pol)

def str2op(op: Any = _UNSET) -> Any:
    sop = ml.str2num(op)
    if ml.ml_bool(ml.ml_not(ml.isempty(sop))):
        op = sop
    else:
        depVar = ml.symvar(op)
        if ml.ml_bool(ml.ml_ne(ml.numel(depVar), 1)):
            ml.error('CHEBFUN:CHEBFUN:str2op:indepvars', 'Incorrect number of independent variables in string input.')
        op = ml.eval(ml.ml_horzcat('@(', ml.ml_cell_get(depVar, ml.ML_COLON), ')', op))
    return op
