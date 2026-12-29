"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/cf.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cf(f: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, M: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, m, n, M) if _a is not _UNSET])
        p = ml.ml_empty()
        q = ml.ml_empty()
        r = ml.ml_empty()
        s = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            n = 0
        if ml.ml_bool(ml.ml_lt(_nargin, 4)):
            M = ml.ml_sub(ml.length(f), 1)
        numCols = ml.ml_dispatch('numColumns', f)
        if ml.ml_bool(ml.ml_gt(numCols, 1)):
            if ml.ml_bool(ml.ml_eq(ml.numel(f), 1)):
                f = ml.ml_dispatch('cheb2quasi', f)
                _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'cf', f, m, n, M)
                p = _out_0
                q = _out_1
                r = _out_2
                s = _out_3
            else:
                r = ml.cell(1, numCols)
                s = ml.zeros(1, numCols)
                for k in ml.ml_iter(ml.ml_colon(1, numCols)):
                    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, cfOneColumn, ml.ml_get(f, ml.ML_COLON, k), m, n, M)
                    pk = _out_0
                    qk = _out_1
                    rk = _out_2
                    sk = _out_3
                    p = ml.ml_set_cow(p, pk, k)
                    q = ml.ml_set_cow(q, qk, k)
                    r = ml.ml_cell_set(r, rk, k)
                    s = ml.ml_set_cow(s, sk, k)
                if ml.ml_bool(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')):
                    p = ml.ml_transpose(p)
                    q = ml.ml_transpose(q)
                    r = ml.ml_transpose(r)
                    s = ml.ml_transpose(s)
        else:
            _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, cfOneColumn, f, m, n, M)
            p = _out_0
            q = _out_1
            r = _out_2
            s = _out_3
        return ml.ml_return_n(_nargout, p, q, r, s)

def cfOneColumn(f: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, M: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, m, n, M) if _a is not _UNSET])
        p = ml.ml_empty()
        q = ml.ml_empty()
        r = ml.ml_empty()
        s = ml.ml_empty()
        if ml.ml_bool(ml.any(ml.isinf(domain(f)))):
            ml.error('CHEBFUN:CHEBFUN:cf:unboundedDomain', 'CF does not work for CHEBFUNs with unbounded domains.')
        if ml.ml_bool(ml.ml_dispatch('issing', f)):
            ml.error('CHEBFUN:cf:singularFunction', 'CF does not support functions with singularities.')
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.numel(ml.ml_getfield(f, 'funs')), 1)) and ml.ml_bool(ml.ml_lt(_nargin, 4)))):
            ml.error('CHEBFUN:CHEBFUN:cf:multipleFuns', 'For CHEBFUNs with multiple FUNs, CF must be called with 4 arguments.')
        if ml.ml_bool(ml.ml_gt(ml.numel(ml.ml_getfield(f, 'funs')), 1)):
            f = chebfun((lambda f=f: (lambda x: ml.feval(f, x)))(), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))), ml.ml_add(M, 1))
        if ml.ml_bool(ml.ml_ge(m, M)):
            p = f
            q = chebfun(1, domain(f))
            r = (lambda p=p: (lambda x: ml.feval(p, x)))()
            s = 0
            return ml.ml_return_n(_nargout, p, q, r, s)
        a = ml.chebcoeffs(f, ml.length(f))
        a = ml.ml_get(a, ml.ml_colon(1, ml.ml_add(M, 1)))
        if ml.ml_bool(ml.any(ml.ml_ne(ml.imag(a), 0))):
            ml.warning('CHEBFUN:CHEBFUN:cf:complex', 'CF does not work for complex valued functions. Taking real part.')
            a = ml.real(a)
        if ml.ml_bool((ml.ml_bool(ml.isempty(n)) or ml.ml_bool(ml.ml_eq(n, 0)))):
            _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, polynomialCF, f, a, m, M)
            p = _out_0
            q = _out_1
            r = _out_2
            s = _out_3
        else:
            _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, rationalCF, f, ml.ml_transpose(ml.ml_get(a, ml.ml_colon(ml.ml_end(a, 0, 1), 1, ml.ml_neg(1)))), m, n, M)
            p = _out_0
            q = _out_1
            r = _out_2
            s = _out_3
        return ml.ml_return_n(_nargout, p, q, r, s)

def polynomialCF(f: Any = _UNSET, a: Any = _UNSET, m: Any = _UNSET, M: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        p = ml.ml_empty()
        q = ml.ml_empty()
        r = ml.ml_empty()
        s = ml.ml_empty()
        opts = ml.ml_empty()
        dom = domain(f)
        if ml.ml_bool(ml.ml_eq(m, ml.ml_sub(M, 1))):
            p = chebfun(ml.ml_get(a, ml.ml_colon(1, M)), dom, 'coeffs')
            q = chebfun(1, dom)
            r = (lambda p=p: (lambda x: ml.feval(p, x)))()
            s = ml.abs(ml.ml_get(a, ml.ml_add(M, 1)))
            return ml.ml_return_n(_nargout, p, q, r, s)
        c = ml.ml_get(a, ml.ml_colon(ml.ml_add(m, 2), ml.ml_add(M, 1)))
        if ml.ml_bool(ml.ml_gt(ml.length(c), 1024)):
            opts = ml.ml_setfield(opts, 'disp', 0)
            opts = ml.ml_setfield(opts, 'issym', 1)
            opts = ml.ml_setfield(opts, 'isreal', 1)
            opts = ml.ml_setfield(opts, 'v0', ml.ml_mrdivide(ml.ones(ml.length(c), 1), ml.length(c)))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, ml.hankel(c), 1, 'lm', opts)
            V = _out_0
            D = _out_1
        else:
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.eig, ml.hankel(c))
            V = _out_0
            D = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.diag(D)))
        s = _out_0
        i = _out_1
        u = ml.ml_get(V, ml.ML_COLON, i)
        u1 = ml.ml_get(u, 1)
        uu = ml.ml_get(u, ml.ml_colon(2, ml.ml_sub(M, m)))
        b = c
        for k in ml.ml_iter(ml.ml_colon(m, ml.ml_neg(m), ml.ml_neg(1))):
            b = ml.ml_vertcat(ml.ml_mrdivide(ml.ml_neg(ml.ml_mtimes(ml.ml_transpose(ml.ml_get(b, ml.ml_colon(1, ml.ml_sub(ml.ml_sub(M, m), 1)))), uu)), u1), b)
        bb = ml.ml_add(ml.ml_get(b, ml.ml_colon(ml.ml_add(m, 1), ml.ml_add(ml.ml_mtimes(2, m), 1))), ml.ml_vertcat(0, ml.ml_get(b, ml.ml_colon(m, 1, ml.ml_neg(1)))))
        pk = ml.ml_sub(ml.ml_get(a, ml.ml_colon(1, ml.ml_add(m, 1))), bb)
        p = chebfun(pk, dom, 'coeffs')
        q = chebfun(1, dom)
        r = (lambda p=p: (lambda x: ml.feval(p, x)))()
        return ml.ml_return_n(_nargout, p, q, r, s)

def rationalCF(f: Any = _UNSET, a: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, M: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if a is not _UNSET:
            a = ml.ml_copy(a)
        p = ml.ml_empty()
        q = ml.ml_empty()
        r = ml.ml_empty()
        s = ml.ml_empty()
        b = ml.ml_empty()
        gam = ml.ml_empty()
        dom = domain(f)
        tolfft = 1e-14
        maxnfft = ml.ml_mpower(2, 17)
        tolCond = 1e13
        tolCondG = 1e3
        a = ml.ml_set_cow(a, ml.ml_mtimes(2, ml.ml_get(a, ml.ml_end(a, 0, 1))), ml.ml_end(a, 0, 1))
        if ml.ml_bool(ml.ml_lt(ml.ml_mrdivide(ml.max(ml.abs(ml.ml_get(a, ml.ml_colon(ml.ml_sub(ml.ml_end(a, 0, 1), 1), 1, ml.ml_neg(2))))), ml.ml_dispatch('vscale', f)), ml.eps)):
            if ml.ml_bool(ml.ml_not((ml.ml_bool(ml.mod(m, 2)) or ml.ml_bool(ml.mod(n, 2))))):
                m = ml.ml_add(m, 1)
            elif ml.ml_bool((ml.ml_bool(ml.mod(m, 2)) and ml.ml_bool(ml.mod(n, 2)))):
                n = ml.ml_sub(n, 1)
                if ml.ml_bool(ml.ml_eq(n, 0)):
                    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'cf', f, m, n, M)
                    p = _out_0
                    q = _out_1
                    r = _out_2
                    s = _out_3
                    return ml.ml_return_n(_nargout, p, q, r, s)
        elif ml.ml_bool(ml.ml_lt(ml.ml_mrdivide(ml.max(ml.abs(ml.ml_get(a, ml.ml_colon(ml.ml_end(a, 0, 1), 1, ml.ml_neg(2))))), ml.ml_dispatch('vscale', f)), ml.eps)):
            if ml.ml_bool((ml.ml_bool(ml.mod(m, 2)) and ml.ml_bool(ml.ml_not(ml.mod(n, 2))))):
                m = ml.ml_add(m, 1)
            elif ml.ml_bool((ml.ml_bool(ml.ml_not(ml.mod(m, 2))) and ml.ml_bool(ml.mod(n, 2)))):
                n = ml.ml_sub(n, 1)
                if ml.ml_bool(ml.ml_eq(n, 0)):
                    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'cf', f, m, n, M)
                    p = _out_0
                    q = _out_1
                    r = _out_2
                    s = _out_3
                    return ml.ml_return_n(_nargout, p, q, r, s)
        _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, getBlock, a, m, n, M)
        s = _out_0
        u = _out_1
        k = _out_2
        l = _out_3
        rflag = _out_4
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(k, 0)) or ml.ml_bool(ml.ml_gt(l, 0)))):
            if ml.ml_bool(rflag):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'chebpade', f, ml.ml_sub(m, k), ml.ml_sub(n, k))
                p = _out_0
                q = _out_1
                r = _out_2
                s = ml.eps
                return ml.ml_return_n(_nargout, p, q, r, s)
            nnew = ml.ml_sub(n, k)
            _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, getBlock, a, ml.ml_add(m, l), nnew, M)
            s = _out_0
            u = _out_1
            knew = _out_2
            lnew = _out_3
            if ml.ml_bool((ml.ml_bool(ml.ml_gt(knew, 0)) or ml.ml_bool(ml.ml_gt(lnew, 0)))):
                n = ml.ml_add(n, l)
                _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, getBlock, a, ml.ml_sub(m, k), n, M)
                s = _out_0
                u = _out_1
                k = _out_2
                l = _out_3
            else:
                n = nnew
        N = ml.max(ml.ml_mpower(2, ml.nextpow2(ml.length(u))), 256)
        ud = ml.polyder(ml.ml_get(u, ml.ml_colon(ml.ml_end(u, 0, 1), 1, ml.ml_neg(1))))
        ud = ml.ml_transpose(ml.ml_get(ud, ml.ml_colon(ml.ml_end(ud, 0, 1), 1, ml.ml_neg(1))))
        ac = ml.ml_mrdivide(ml.fft(ml.conj(ml.ml_rdivide(ml.fft(ud, N), ml.fft(u, N)))), N)
        act = ml.zeros(N, 1)
        while ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_sub(1, ml.ml_rdivide(ml.ml_get(act, ml.ml_colon(ml.ml_sub(ml.ml_end(act, 0, 1), n), ml.ml_sub(ml.ml_end(act, 0, 1), 1))), ml.ml_get(ac, ml.ml_colon(ml.ml_sub(ml.ml_end(ac, 0, 1), n), ml.ml_sub(ml.ml_end(ac, 0, 1), 1))))), ml.inf), tolfft)) and ml.ml_bool(ml.ml_lt(N, maxnfft)))):
            act = ac
            N = ml.ml_mtimes(2, N)
            ac = ml.ml_mrdivide(ml.fft(ml.conj(ml.ml_rdivide(ml.fft(ud, N), ml.fft(u, N)))), N)
        ac = ml.real(ac)
        b = ml.ones(1, ml.ml_add(n, 1))
        for j in ml.ml_iter(ml.ml_colon(1, n)):
            b = ml.ml_set_cow(b, ml.ml_mrdivide(ml.ml_neg(ml.ml_mtimes(ml.ml_get(b, ml.ml_colon(1, j)), ml.ml_get(ac, ml.ml_colon(ml.ml_sub(ml.ml_end(ac, 0, 1), j), ml.ml_sub(ml.ml_end(ac, 0, 1), 1))))), j), ml.ml_add(j, 1))
        z = ml.roots(b)
        if ml.ml_bool(ml.any(ml.ml_gt(ml.abs(z), 1))):
            ml.warning('CHEBFUN:CHEBFUN:cf:illConditioned', 'Ill-conditioning detected. Results may be inaccurate.')
        z = ml.ml_get(z, ml.ml_lt(ml.abs(z), 1))
        rho = ml.ml_mrdivide(1, ml.max(ml.abs(z)))
        z = ml.ml_mtimes(0.5, ml.ml_add(z, ml.ml_rdivide(1, z)))
        qt = ml.ml_dispatch('newDomain', chebfun((lambda z=z: (lambda x: ml.real(ml.ml_mrdivide(ml.prod(ml.ml_sub(x, z)), ml.prod(ml.ml_neg(z))))))(), 'vectorize'), dom)
        q = chebfun()
        q = ml.ml_dispatch('defineInterval', q, dom, qt)
        v = ml.ml_get(u, ml.ml_colon(ml.ml_end(u, 0, 1), 1, ml.ml_neg(1)))
        N = ml.max(ml.ml_mpower(2, ml.nextpow2(ml.length(u))), 256)
        ac = ml.ml_mrdivide(ml.fft(ml.ml_times(ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), M), ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(N, 1)))), N)), ml.conj(ml.ml_rdivide(ml.fft(u, N), ml.fft(v, N))))), N)
        act = ml.zeros(N, 1)
        while ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_sub(1, ml.ml_rdivide(ml.ml_get(act, ml.ml_colon(1, ml.ml_add(m, 1))), ml.ml_get(ac, ml.ml_colon(1, ml.ml_add(m, 1))))), ml.inf), tolfft)) and ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_sub(1, ml.ml_rdivide(ml.ml_get(act, ml.ml_colon(ml.ml_add(ml.ml_sub(ml.ml_end(act, 0, 1), m), 1), ml.ml_end(act, 0, 1))), ml.ml_get(ac, ml.ml_colon(ml.ml_add(ml.ml_sub(ml.ml_end(ac, 0, 1), m), 1), ml.ml_end(ac, 0, 1))))), ml.inf), tolfft)))) and ml.ml_bool(ml.ml_lt(N, maxnfft)))):
            act = ac
            N = ml.ml_mtimes(2, N)
            ac = ml.ml_mrdivide(ml.fft(ml.ml_times(ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), M), ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(N, 1)))), N)), ml.conj(ml.ml_rdivide(ml.fft(u, N), ml.fft(v, N))))), N)
        ac = ml.ml_mtimes(s, ml.real(ac))
        ct = ml.ml_sub(ml.ml_sub(ml.ml_get(a, ml.ml_colon(ml.ml_end(a, 0, 1), ml.ml_sub(ml.ml_end(a, 0, 1), m), ml.ml_neg(1))), ml.ml_ctranspose(ml.ml_get(ac, ml.ml_colon(1, ml.ml_add(m, 1))))), ml.ml_horzcat(ml.ml_get(ac, 1), ml.ml_ctranspose(ml.ml_get(ac, ml.ml_colon(ml.ml_end(ac, 0, 1), ml.ml_add(ml.ml_sub(ml.ml_end(ac, 0, 1), m), 1), ml.ml_neg(1))))))
        s = ml.abs(s)
        qRecip = chebfun((lambda q=q: (lambda x: ml.ml_rdivide(1, ml.feval(q, x))))(), dom, ml.ceil(ml.ml_mrdivide(ml.log(ml.ml_mrdivide(ml.ml_mrdivide(4, ml.eps), ml.ml_sub(rho, 1))), ml.log(rho))))
        gam = ml.flipud(ml.chebcoeffs(qRecip, ml.length(qRecip)))
        gam = ml.ml_transpose(gam)
        gam = ml.ml_horzcat(ml.zeros(1, ml.ml_sub(ml.ml_add(ml.ml_mtimes(2, m), 1), ml.length(gam))), gam)
        gam = ml.ml_get(gam, ml.ml_colon(ml.ml_end(gam, 0, 1), ml.ml_sub(ml.ml_end(gam, 0, 1), ml.ml_mtimes(2, m)), ml.ml_neg(1)))
        gam = ml.ml_set_cow(gam, ml.ml_mtimes(2, ml.ml_get(gam, 1)), 1)
        gam = ml.toeplitz(gam)
        A = ml.ml_get(gam, ml.ml_colon(1, m), ml.ml_colon(1, m))
        B = ml.ml_get(gam, ml.ml_colon(1, m), ml.ml_add(m, 1))
        C = ml.ml_get(gam, ml.ml_colon(1, m), ml.ml_colon(ml.ml_end(gam, 1, 2), ml.ml_add(m, 2), ml.ml_neg(1)))
        G = ml.ml_sub(ml.ml_add(A, C), ml.ml_mrdivide(ml.ml_mtimes(2, ml.ml_mtimes(B, ml.ml_ctranspose(B))), ml.ml_get(gam, 1, 1)))
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.ml_mrdivide(ml.cond(G), s), tolCond)) and ml.ml_bool(ml.ml_gt(ml.cond(G), tolCondG)))):
            ml.warning('CHEBFUN:CHEBFUN:cf:illConditioned', 'Ill-conditioning detected. Results may be inaccurate.')
        bc = ml.ml_mldivide(G, ml.ml_mtimes(ml.ml_neg(2), ml.ml_sub(ml.ml_mrdivide(ml.ml_mtimes(B, ml.ml_get(ct, 1)), ml.ml_get(gam, 1, 1)), ml.ml_ctranspose(ml.ml_get(ct, ml.ml_colon(ml.ml_add(m, 1), 2, ml.ml_neg(1)))))))
        bc0 = ml.ml_mrdivide(ml.ml_sub(ml.ml_get(ct, 1), ml.ml_mtimes(ml.ml_ctranspose(B), bc)), ml.ml_get(gam, 1, 1))
        bc = ml.ml_horzcat(bc0, ml.ml_ctranspose(ml.ml_get(bc, ml.ml_colon(ml.ml_end(bc, 0, 1), 1, ml.ml_neg(1)))))
        p = chebfun(ml.ml_transpose(bc), dom, 'coeffs')
        r = (lambda p=p, q=q: (lambda x: ml.ml_rdivide(ml.feval(p, x), ml.feval(q, x))))()
        return ml.ml_return_n(_nargout, p, q, r, s)

def getBlock(a: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, M: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        s = ml.ml_empty()
        u = ml.ml_empty()
        k = ml.ml_empty()
        l = ml.ml_empty()
        rFlag = ml.ml_empty()
        opts = ml.ml_empty()
        tol = 1e-14
        if ml.ml_bool(ml.ml_gt(n, ml.ml_add(ml.ml_add(M, m), 1))):
            c = ml.zeros(1, ml.ml_sub(ml.ml_sub(ml.ml_sub(n, m), M), 1))
            nn = ml.ml_add(ml.ml_add(M, m), 1)
        else:
            c = ml.ml_empty()
            nn = n
        c = ml.ml_horzcat(c, ml.ml_get(a, ml.ml_sub(ml.ml_add(M, 1), ml.abs(ml.ml_colon(ml.ml_add(ml.ml_sub(m, nn), 1), M)))))
        if ml.ml_bool(ml.ml_gt(ml.length(c), 1024)):
            opts = ml.ml_setfield(opts, 'disp', 0)
            opts = ml.ml_setfield(opts, 'issym', 1)
            opts = ml.ml_setfield(opts, 'isreal', 1)
            opts = ml.ml_setfield(opts, 'v0', ml.ml_mrdivide(ml.ones(ml.length(c), 1), ml.length(c)))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, ml.hankel(c), ml.min(ml.ml_add(n, 10), ml.length(c)), 'lm', opts)
            V = _out_0
            D = _out_1
        else:
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.eig, ml.hankel(c))
            V = _out_0
            D = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, ml.abs(ml.diag(D)), 'descend')
        S = _out_0
        i = _out_1
        s = ml.ml_get(D, ml.ml_get(i, ml.ml_add(n, 1)), ml.ml_get(i, ml.ml_add(n, 1)))
        u = ml.ml_get(V, ml.ML_COLON, ml.ml_get(i, ml.ml_add(n, 1)))
        tmp = ml.ml_lt(ml.abs(ml.ml_sub(S, ml.abs(s))), tol)
        k = 0
        l = 0
        while ml.ml_bool((ml.ml_bool(ml.ml_lt(k, n)) and ml.ml_bool(ml.ml_get(tmp, ml.ml_sub(n, k))))):
            k = ml.ml_add(k, 1)
        while ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.ml_add(ml.ml_add(n, l), 2), ml.length(tmp))) and ml.ml_bool(ml.ml_get(tmp, ml.ml_add(ml.ml_add(n, l), 2))))):
            l = ml.ml_add(l, 1)
        rFlag = ml.ml_eq(ml.ml_add(ml.ml_add(n, l), 2), ml.length(tmp))
        return ml.ml_return_n(_nargout, s, u, k, l, rFlag)
