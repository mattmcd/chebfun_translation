"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/trigremez.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
trigBary = LazySymbol('chebfun_target.translated.trigBary', 'trigBary')
trigBaryWeights = LazySymbol('chebfun_target.translated.trigBaryWeights', 'trigBaryWeights')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def trigremez(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        status = ml.ml_empty()
        if ml.ml_bool(ml.isempty(f)):
            varargout = ml.ml_cell((f,))
            return ml.ml_unpack_varargout(varargout, _nargout)
        normf = ml.norm(f)
        if ml.ml_bool(ml.ml_not(ml.isreal(f))):
            ml.error('CHEBFUN:CHEBFUN:trigremez:real', 'TRIGREMEZ only supports real-valued functions.')
        if ml.ml_bool(ml.ml_gt(ml.ml_dispatch('numColumns', f), 1)):
            ml.error('CHEBFUN:CHEBFUN:trigremez:quasi', 'TRIGREMEZ does not currently support quasimatrices.')
        if ml.ml_bool(ml.ml_dispatch('issing', f)):
            ml.error('CHEBFUN:CHEBFUN:trigremez:singularFunction', 'TRIGREMEZ does not currently support functions with singularities.')
        if ml.ml_bool(ml.any(ml.isinf(ml.abs(domain(f))))):
            ml.error('CHEBFUN:CHEBFUN:trigremez:unboundedDomain', 'Function must be defined on a bounded domain.')
        if ml.ml_bool(ml.ml_dispatch('isdelta', f)):
            ml.error('CHEBFUN:CHEBFUN:trigremez:deltaFunctions', 'Function must not have any delta functions.')
        _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, parseInputs, f, *(varargin[0] if varargin else ()))
        m = _out_0
        n = _out_1
        N = _out_2
        rational_mode = _out_3
        opts = _out_4
        iter = 0
        delta = normf
        deltamin = ml.inf
        diffx = 1
        dom = ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1)))
        a = ml.ml_get(dom, 1)
        b = ml.ml_get(dom, ml.ml_end(dom, 0, 1))
        f = ml.ml_dispatch('newDomain', f, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
        q = chebfun(1, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig')
        qmin = q
        xk = trigpts(N, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
        xo = xk
        if ml.ml_bool(ml.ml_getfield(opts, 'displayIter')):
            ml.disp('It.     Max(|Error|)       |ErrorRef|      Delta ErrorRef      Delta Ref')
        while ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.ml_mrdivide(delta, normf), ml.ml_getfield(opts, 'tol'))) and ml.ml_bool(ml.ml_lt(iter, ml.ml_getfield(opts, 'maxIter'))))) and ml.ml_bool(ml.ml_gt(diffx, 0)))):
            fk = ml.feval(f, xk)
            if ml.ml_bool(rational_mode):
                _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, computeTrialFunctionRational, fk, xk, m, n, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
                p = _out_0
                q = _out_1
                r = _out_2
                h = _out_3
                xk = _out_4
            else:
                w = trigBaryWeights(xk)
                _out_0, _out_1 = ml.ml_call_nargout(2, computeTrialFunctionPolynomial, fk, xk, w, m, N, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
                p = _out_0
                h = _out_1
            if ml.ml_bool(ml.ml_eq(h, 0)):
                h = 1e-19
            if ml.ml_bool(rational_mode):
                g = r
            else:
                g = p
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, exchange, xk, h, 2, f, g, N)
            xk = _out_0
            err = _out_1
            err_handle = _out_2
            if ml.ml_bool(ml.ml_gt(ml.ml_mrdivide(err, normf), 1e5)):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, exchange, xo, h, 1, f, g, N)
                xk = _out_0
                err = _out_1
                err_handle = _out_2
            diffx = ml.max(ml.abs(ml.ml_sub(xo, xk)))
            delta = ml.ml_sub(err, ml.abs(h))
            if ml.ml_bool(ml.ml_lt(delta, deltamin)):
                pmin = p
                if ml.ml_bool(ml.ml_gt(n, 0)):
                    qmin = q
                errmin = err
                xkmin = xk
                deltamin = delta
            if ml.ml_bool(ml.ml_getfield(opts, 'plotIter')):
                doPlotIter(xo, xk, err_handle, dom)
            if ml.ml_bool(ml.ml_getfield(opts, 'displayIter')):
                doDisplayIter(iter, err, h, delta, normf, diffx)
            xo = xk
            iter = ml.ml_add(iter, 1)
        p = pmin
        q = qmin
        err = errmin
        delta = deltamin
        forwardMap = (lambda a=a, b=b: (lambda y: ml.ml_add(ml.ml_mrdivide(ml.ml_mtimes(b, ml.ml_add(y, ml.pi)), ml.ml_mtimes(2, ml.pi)), ml.ml_mrdivide(ml.ml_mtimes(a, ml.ml_sub(ml.pi, y)), ml.ml_mtimes(2, ml.pi)))))()
        xk = ml.ml_get(forwardMap, xkmin)
        if ml.ml_bool(ml.ml_gt(ml.ml_mrdivide(delta, normf), ml.ml_getfield(opts, 'tol'))):
            ml.warning('CHEBFUN:CHEBFUN:trigremez:convergence', ml.ml_horzcat('Remez algorithm did not converge after ', ml.num2str(iter), ' iterations to the tolerance ', ml.num2str(ml.ml_getfield(opts, 'tol')), '.'))
        status = ml.ml_setfield(status, 'delta', ml.ml_mrdivide(delta, normf))
        status = ml.ml_setfield(status, 'iter', iter)
        status = ml.ml_setfield(status, 'diffx', diffx)
        status = ml.ml_setfield(status, 'xk', xk)
        p = ml.ml_dispatch('newDomain', p, ml.ml_horzcat(a, b))
        q = ml.ml_dispatch('newDomain', q, ml.ml_horzcat(a, b))
        if ml.ml_bool(rational_mode):
            varargout = ml.ml_cell((p, q, (lambda p=p, q=q: (lambda x: ml.ml_rdivide(ml.feval(p, x), ml.feval(q, x))))(), err, status))
        else:
            varargout = ml.ml_cell((p, err, status))
        return ml.ml_unpack_varargout(varargout, _nargout)

def parseInputs(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        m = ml.ml_empty()
        n = ml.ml_empty()
        N = ml.ml_empty()
        rationalMode = ml.ml_empty()
        opts = ml.ml_empty()
        m = ml.ml_cell_get(varargin, 1)
        varargin = ml.ml_set_cow(varargin, ml.ml_empty(), 1)
        rationalMode = ml.false
        if ml.ml_bool(ml.ml_ge(ml.length(varargin), 1)):
            n = ml.ml_cell_get(varargin, 1)
            if ml.ml_bool((ml.ml_bool(ml.isfloat(n)) and ml.ml_bool(ml.ml_eq(ml.length(n), 1)))):
                if ml.ml_bool(ml.ml_gt(n, 0)):
                    rationalMode = ml.true
                varargin = ml.ml_get(varargin, ml.ml_colon(2, ml.ml_end(varargin, 0, 1)))
            else:
                n = 0
        else:
            n = 0
        if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(m, 0)) or ml.ml_bool(ml.ml_lt(n, 0)))) or ml.ml_bool(ml.ml_ne(m, ml.round(m))))) or ml.ml_bool(ml.ml_ne(n, ml.round(n))))):
            ml.error('CHEBFUN:CHEBFUN:trigremez:parseInputs', 'Degree of approximation must be a nonnegative integer.')
        N = ml.ml_add(ml.ml_mtimes(2, ml.ml_add(m, n)), 2)
        baseTol = 1e-15
        opts = ml.ml_setfield(opts, 'tol', ml.ml_mtimes(baseTol, ml.ml_add(ml.ml_mrdivide(N, 2), 10)))
        opts = ml.ml_setfield(opts, 'maxIter', 100)
        opts = ml.ml_setfield(opts, 'displayIter', ml.false)
        opts = ml.ml_setfield(opts, 'plotIter', ml.false)
        for k in ml.ml_iter(ml.ml_colon(1, ml.length(varargin), 2)):
            if ml.ml_bool(ml.strcmpi('tol', ml.ml_cell_get(varargin, k))):
                opts = ml.ml_setfield(opts, 'tol', ml.ml_cell_get(varargin, ml.ml_add(k, 1)))
            elif ml.ml_bool(ml.strcmpi('maxiter', ml.ml_cell_get(varargin, k))):
                opts = ml.ml_setfield(opts, 'maxIter', ml.ml_cell_get(varargin, ml.ml_add(k, 1)))
            elif ml.ml_bool(ml.strcmpi('display', ml.ml_cell_get(varargin, k))):
                opts = ml.ml_setfield(opts, 'displayIter', ml.true)
            elif ml.ml_bool(ml.strcmpi('plotfcns', ml.ml_cell_get(varargin, k))):
                opts = ml.ml_setfield(opts, 'plotIter', ml.true)
            else:
                ml.error('CHEBFUN:CHEBFUN:trigremez:badInput', 'Unrecognized sequence of input parameters.')
        return ml.ml_return_n(_nargout, m, n, N, rationalMode, opts)

def computeTrialFunctionPolynomial(fk: Any = _UNSET, xk: Any = _UNSET, w: Any = _UNSET, m: Any = _UNSET, N: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        p = ml.ml_empty()
        h = ml.ml_empty()
        sigma = ml.ml_empty()
        sigma = ml.ones(N, 1)
        sigma = ml.ml_set_cow(sigma, ml.ml_neg(1), ml.ml_colon(2, ml.ml_end(sigma, 0, 1), 2))
        h = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_ctranspose(w), fk), ml.ml_mtimes(ml.ml_ctranspose(w), sigma))
        pk = ml.ml_sub(fk, ml.ml_mtimes(h, sigma))
        p = chebfun((lambda dom=dom, pk=pk, xk=xk: (lambda x: trigBary(x, pk, xk, dom)))(), dom, ml.ml_add(ml.ml_mtimes(2, m), 1), 'trig')
        return ml.ml_return_n(_nargout, p, h)

def computeTrialFunctionRational(f_th: Any = _UNSET, th: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        p = ml.ml_empty()
        q = ml.ml_empty()
        r = ml.ml_empty()
        hk = ml.ml_empty()
        P = ml.ml_empty()
        Q = ml.ml_empty()
        imag_tol = 1e-13
        T = ml.ml_sub(ml.ml_get(dom, ml.ml_end(dom, 0, 1)), ml.ml_get(dom, 1))
        P = ml.ml_set_cow(P, ml.ones(ml.length(th), 1), ml.ML_COLON, 1)
        for j in ml.ml_iter(ml.ml_colon(1, m)):
            P = ml.ml_set_cow(P, ml.cos(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, j), ml.pi), T), th)), ml.ML_COLON, ml.ml_mtimes(2, j))
            P = ml.ml_set_cow(P, ml.sin(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, j), ml.pi), T), th)), ml.ML_COLON, ml.ml_add(ml.ml_mtimes(2, j), 1))
        Q = ml.ml_set_cow(Q, ml.ones(ml.length(th), 1), ml.ML_COLON, 1)
        for j in ml.ml_iter(ml.ml_colon(1, n)):
            Q = ml.ml_set_cow(Q, ml.cos(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, j), ml.pi), T), th)), ml.ML_COLON, ml.ml_mtimes(2, j))
            Q = ml.ml_set_cow(Q, ml.sin(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, j), ml.pi), T), th)), ml.ML_COLON, ml.ml_add(ml.ml_mtimes(2, j), 1))
        N = ml.ml_add(m, n)
        F = ml.diag(f_th)
        A = ml.ml_horzcat(P, ml.ml_mtimes(ml.ml_neg(F), Q))
        I = ml.diag(ml.ml_power(ml.ml_neg(1), ml.ml_colon(0, ml.ml_add(ml.ml_mtimes(2, N), 1))))
        B = ml.ml_mtimes(ml.ml_neg(I), ml.ml_horzcat(ml.zeros(ml.size(P)), Q))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.eig, A, B)
        V = _out_0
        h = _out_1
        h = ml.diag(h)
        valid_count = 0
        for j in ml.ml_iter(ml.ml_colon(1, ml.size(V, 2))):
            if ml.ml_bool((ml.ml_bool(ml.isinf(ml.ml_get(h, j))) or ml.ml_bool(ml.ml_gt(ml.abs(ml.imag(ml.ml_get(h, j))), imag_tol)))):
                continue
            a = ml.ml_get(V, ml.ml_colon(1, ml.ml_add(ml.ml_mtimes(2, m), 1)), j)
            b = ml.ml_get(V, ml.ml_colon(ml.ml_add(ml.ml_mtimes(2, m), 2), ml.ml_end(V, 0, 2)), j)
            tmp = ml.ml_mrdivide(ml.ml_sub(ml.ml_get(a, ml.ml_colon(2, ml.ml_end(a, 0, 1), 2)), ml.ml_mtimes(1j, ml.ml_get(a, ml.ml_colon(3, ml.ml_end(a, 0, 1), 2)))), 2)
            ac = ml.ml_vertcat(ml.flipud(ml.conj(tmp)), ml.ml_get(a, 1), tmp)
            tmp = ml.ml_mrdivide(ml.ml_sub(ml.ml_get(b, ml.ml_colon(2, ml.ml_end(b, 0, 1), 2)), ml.ml_mtimes(1j, ml.ml_get(b, ml.ml_colon(3, ml.ml_end(b, 0, 1), 2)))), 2)
            bc = ml.ml_vertcat(ml.flipud(ml.conj(tmp)), ml.ml_get(b, 1), tmp)
            q_tmp = chebfun(bc, dom, 'coeffs', 'trig')
            roots_q = ml.roots(q_tmp)
            if ml.ml_bool(ml.isempty(roots_q)):
                q = q_tmp
                p = chebfun(ac, dom, 'coeffs', 'trig')
                r = ml.ml_rdivide(p, q)
                valid_count = ml.ml_add(valid_count, 1)
                hk = ml.ml_get(h, j)
        if ml.ml_bool(ml.ml_eq(valid_count, 0)):
            ml.error('trigremez:computeTrialFunctionRationl', 'no pole free approximation found')
        return ml.ml_return_n(_nargout, p, q, r, hk, th)

def exchange(xk: Any = _UNSET, h: Any = _UNSET, method: Any = _UNSET, f: Any = _UNSET, g: Any = _UNSET, Npts: Any = _UNSET) -> Any:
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
        e_num = ml.diff(ml.ml_sub(f, g))
        err_handle = (lambda f=f, g=g: (lambda x: ml.ml_sub(ml.feval(f, x), ml.feval(g, x))))()
        rts = ml.roots(e_num, 'nobreaks')
        rr = ml.ml_vertcat(ml.ml_get(ml.ml_getfield(f, 'domain', False), 1), rts)
        if ml.ml_bool(ml.ml_eq(method, 1)):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.feval(err_handle, rr)))
            ignored = _out_0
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

def doPlotIter(xo: Any = _UNSET, xk: Any = _UNSET, err_handle: Any = _UNSET, dom: Any = _UNSET) -> Any:
    xxk = ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, ml.ml_end(dom, 0, 1)), 5000)
    dxxk = ml.linspace(ml.ml_neg(ml.pi), ml.pi, 5000)
    forwardMap = (lambda dom=dom: (lambda y: ml.ml_add(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_get(dom, ml.ml_end(dom, 0, 1)), ml.ml_add(y, ml.pi)), ml.ml_mtimes(2, ml.pi)), ml.ml_mrdivide(ml.ml_mtimes(ml.ml_get(dom, 1), ml.ml_sub(ml.pi, y)), ml.ml_mtimes(2, ml.pi)))))()
    xo = ml.ml_get(forwardMap, xo)
    ml.plot(xo, ml.ml_mtimes(0, xo), 'or', 'MarkerSize', 12)
    holdState = ml.ishold()
    # command: hold on
    xk = ml.ml_get(forwardMap, xk)
    ml.plot(xk, ml.ml_mtimes(0, xk), '*k', 'MarkerSize', 12)
    ml.plot(xxk, ml.ml_get(err_handle, dxxk))
    if ml.ml_bool(ml.ml_not(holdState)):
        # command: hold off
        pass
    ml.xlim(dom)
    ml.legend('Current Ref.', 'Next Ref.', 'Error')
    ml.drawnow()
    return None

def doDisplayIter(iter: Any = _UNSET, err: Any = _UNSET, h: Any = _UNSET, delta: Any = _UNSET, normf: Any = _UNSET, diffx: Any = _UNSET) -> Any:
    ml.disp(ml.ml_horzcat(ml.num2str(iter), '        ', ml.num2str(err, '%5.4e'), '        ', ml.num2str(ml.abs(h), '%5.4e'), '        ', ml.num2str(ml.ml_mrdivide(delta, normf), '%5.4e'), '        ', ml.num2str(diffx, '%5.4e')))
    return None
