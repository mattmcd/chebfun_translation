"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/hermpts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
lagpts = LazySymbol('chebfun_target.translated.lagpts', 'lagpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def hermpts(n: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        method = 'default'
        type = 'phys'
        if ml.ml_bool(ml.ml_lt(n, 0)):
            ml.error('CHEBFUN:hermpts:n', 'First input should be a positive integer.')
        if ml.ml_bool(ml.ml_eq(n, 0)):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.deal, ml.ml_empty())
            x = _out_0
            w = _out_1
            v = _out_2
            return ml.ml_return_n(_nargout, x, w, v)
        while ml.ml_bool(ml.ml_not(ml.isempty(varargin))):
            s = ml.ml_cell_get(varargin, 1)
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), 1)
            if ml.ml_bool(ml.strcmpi(s, 'GW')):
                method = 'GW'
            elif ml.ml_bool(ml.strcmpi(s, 'glr')):
                method = 'GLR'
            elif ml.ml_bool(ml.strcmpi(s, 'rec')):
                method = 'REC'
            elif ml.ml_bool(ml.strcmpi(s, 'lag')):
                method = 'LAG'
            elif ml.ml_bool(ml.strcmpi(s, 'asy')):
                method = 'ASY'
            elif ml.ml_bool(ml.strncmpi(s, 'phys', 3)):
                type = 'phys'
            elif ml.ml_bool(ml.strncmpi(s, 'prob', 3)):
                type = 'prob'
            else:
                ml.error('CHEBFUN:hermpts:input', 'Unrecognised input string; %s.', s)
        if ml.ml_bool(ml.ml_eq(n, 1)):
            x = 0
            w = ml.sqrt(ml.pi)
            v = 1
        elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(n, 21)) and ml.ml_bool(ml.strcmpi(method, 'default')))) or ml.ml_bool(ml.strcmpi(method, 'GW')))):
            beta = ml.sqrt(ml.ml_mtimes(0.5, ml.ml_colon(1, ml.ml_sub(n, 1))))
            T = ml.ml_add(ml.diag(beta, 1), ml.diag(beta, ml.ml_neg(1)))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.eig, T)
            V = _out_0
            D = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, ml.diag(D))
            x = _out_0
            indx = _out_1
            w = ml.ml_mtimes(ml.sqrt(ml.pi), ml.ml_power(ml.ml_get(V, 1, indx), 2))
            v = ml.ml_transpose(ml.abs(ml.ml_get(V, 1, indx)))
            v = ml.ml_rdivide(v, ml.max(v))
            v = ml.ml_set_cow(v, ml.ml_neg(ml.ml_get(v, ml.ml_colon(2, n, 2))), ml.ml_colon(2, n, 2))
            ii = ml.ml_colon(1, ml.floor(ml.ml_mrdivide(n, 2)))
            x = ml.ml_get(x, ii)
            w = ml.ml_get(w, ii)
            vmid = ml.ml_get(v, ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1))
            v = ml.ml_get(v, ii)
            if ml.ml_bool(ml.mod(n, 2)):
                x = ml.ml_vertcat(x, 0, ml.ml_neg(ml.ml_get(x, ml.ml_colon(ml.ml_end(x, 0, 1), 1, ml.ml_neg(1)))))
                w = ml.ml_horzcat(w, ml.ml_sub(ml.sqrt(ml.pi), ml.sum(ml.ml_mtimes(2, w))), ml.ml_get(w, ml.ml_colon(ml.ml_end(w, 0, 1), 1, ml.ml_neg(1))))
                v = ml.ml_vertcat(v, vmid, ml.ml_get(v, ml.ml_colon(ml.ml_end(v, 0, 1), 1, ml.ml_neg(1))))
            else:
                x = ml.ml_vertcat(x, ml.ml_neg(ml.ml_get(x, ml.ml_colon(ml.ml_end(x, 0, 1), 1, ml.ml_neg(1)))))
                w = ml.ml_horzcat(w, ml.ml_get(w, ml.ml_colon(ml.ml_end(w, 0, 1), 1, ml.ml_neg(1))))
                v = ml.ml_vertcat(v, ml.ml_neg(ml.ml_get(v, ml.ml_colon(ml.ml_end(v, 0, 1), 1, ml.ml_neg(1)))))
        elif ml.ml_bool(ml.strcmpi(method, 'GLR')):
            _out_0, _out_1 = ml.ml_call_nargout(2, alg0_Herm, n)
            x = _out_0
            ders = _out_1
            w = ml.ml_ctranspose(ml.ml_rdivide(ml.ml_mtimes(2, ml.exp(ml.ml_neg(ml.ml_power(x, 2)))), ml.ml_power(ders, 2)))
            v = ml.ml_rdivide(ml.exp(ml.ml_mrdivide(ml.ml_neg(ml.ml_power(x, 2)), 2)), ders)
            v = ml.ml_rdivide(v, ml.max(ml.abs(v)))
            if ml.ml_bool(ml.ml_not(ml.mod(n, 2))):
                ii = ml.ml_colon(ml.ml_add(ml.ml_mrdivide(n, 2), 1), n)
                v = ml.ml_set_cow(v, ml.ml_neg(ml.ml_get(v, ii)), ii)
        elif ml.ml_bool(ml.strcmpi(method, 'LAG')):
            if ml.ml_bool(ml.mod(n, 2)):
                nh = ml.ml_mrdivide(ml.ml_sub(n, 1), 2)
                _out_0, _out_1 = ml.ml_call_nargout(2, lagpts, nh, ml.ml_mrdivide(1, 2))
                x = _out_0
                w = _out_1
                w = ml.ml_mrdivide(ml.ml_rdivide(w, ml.ml_ctranspose(x)), 2)
                w0 = ml.ml_mrdivide(ml.ml_mrdivide(ml.ml_mtimes(ml.pi, ml.factorial(nh)), n), ml.gamma(ml.ml_add(nh, ml.ml_mrdivide(1, 2))))
                if ml.ml_bool(ml.ml_gt(nh, 64)):
                    ratio = ml.ml_add(ml.ml_add(ml.ml_sub(ml.ml_sub(ml.ml_add(ml.ml_add(ml.ml_sub(ml.ml_sub(ml.ml_add(ml.ml_add(1, ml.ml_mrdivide(ml.ml_mrdivide(1, 8), nh)), ml.ml_mrdivide(ml.ml_mrdivide(1, 128), ml.ml_mpower(nh, 2))), ml.ml_mrdivide(ml.ml_mrdivide(5, 1024), ml.ml_mpower(nh, 3))), ml.ml_mrdivide(ml.ml_mrdivide(21, 32768), ml.ml_mpower(nh, 4))), ml.ml_mrdivide(ml.ml_mrdivide(399, 262144), ml.ml_mpower(nh, 5))), ml.ml_mrdivide(ml.ml_mrdivide(869, 4194304), ml.ml_mpower(nh, 6))), ml.ml_mrdivide(ml.ml_mrdivide(39325, 33554432), ml.ml_mpower(nh, 7))), ml.ml_mrdivide(ml.ml_mrdivide(334477, 2147483648), ml.ml_mpower(nh, 8))), ml.ml_mrdivide(ml.ml_mrdivide(28717403, 17179869184), ml.ml_mpower(nh, 9))), ml.ml_mrdivide(ml.ml_mrdivide(59697183, 274877906944), ml.ml_mpower(nh, 10)))
                    w0 = ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(ml.pi, ratio), n), ml.sqrt(nh))
                w = ml.ml_horzcat(ml.fliplr(w), w0, w)
                x = ml.sqrt(x)
                x = ml.ml_vertcat(ml.ml_neg(ml.flipud(x)), 0, x)
            else:
                _out_0, _out_1 = ml.ml_call_nargout(2, lagpts, ml.ml_mrdivide(n, 2), ml.ml_mrdivide(ml.ml_neg(1), 2))
                x = _out_0
                w = _out_1
                x = ml.sqrt(x)
                x = ml.ml_vertcat(ml.ml_neg(ml.flipud(x)), x)
                w = ml.ml_mrdivide(ml.ml_horzcat(ml.fliplr(w), w), 2)
            v = ml.ml_mrdivide(ml.ml_times(ml.ml_power(ml.ml_neg(1), ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(n, 1)))), ml.sqrt(w)), ml.sqrt(ml.max(w)))
        elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(n, 200)) and ml.ml_bool(ml.strcmpi(method, 'default')))) or ml.ml_bool(ml.strcmpi(method, 'REC')))):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, hermpts_rec, n)
            x = _out_0
            w = _out_1
            v = _out_2
        else:
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, hermpts_asy, n)
            x = _out_0
            w = _out_1
            v = _out_2
        w = ml.ml_mtimes(ml.ml_mrdivide(ml.sqrt(ml.pi), ml.sum(w)), w)
        if ml.ml_bool(ml.strcmpi(type, 'prob')):
            x = ml.ml_mtimes(x, ml.sqrt(2))
            w = ml.ml_mtimes(w, ml.sqrt(2))
        return ml.ml_return_n(_nargout, x, w, v)

def alg0_Herm(n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        roots = ml.ml_empty()
        ders = ml.ml_empty()
        Hm2 = 0
        Hm1 = ml.ml_mpower(ml.pi, ml.ml_mrdivide(ml.ml_neg(1), 4))
        Hpm2 = 0
        Hpm1 = 0
        for k in ml.ml_iter(ml.ml_colon(0, ml.ml_sub(n, 1))):
            H = ml.ml_mtimes(ml.ml_neg(ml.sqrt(ml.ml_mrdivide(k, ml.ml_add(k, 1)))), Hm2)
            Hp = ml.ml_sub(ml.ml_mtimes(ml.sqrt(ml.ml_mrdivide(2, ml.ml_add(k, 1))), Hm1), ml.ml_mtimes(ml.sqrt(ml.ml_mrdivide(k, ml.ml_add(k, 1))), Hpm2))
            Hm2 = Hm1
            Hm1 = H
            Hpm2 = Hpm1
            Hpm1 = Hp
        roots = ml.zeros(n, 1)
        ders = ml.zeros(n, 1)
        if ml.ml_bool(ml.mod(n, 2)):
            roots = ml.ml_set_cow(roots, 0, ml.ml_mrdivide(ml.ml_sub(n, 1), 2))
            ders = ml.ml_set_cow(ders, Hp, ml.ml_mrdivide(ml.ml_add(n, 1), 2))
        else:
            _out_0, _out_1 = ml.ml_call_nargout(2, alg2_Herm, H, n)
            roots = ml.ml_set_cow(roots, _out_0, ml.ml_add(ml.ml_mrdivide(n, 2), 1))
            ders = ml.ml_set_cow(ders, _out_1, ml.ml_add(ml.ml_mrdivide(n, 2), 1))
        _out_0, _out_1 = ml.ml_call_nargout(2, alg1_Herm, roots, ders)
        roots = _out_0
        ders = _out_1
        return ml.ml_return_n(_nargout, roots, ders)

def alg1_Herm(roots: Any = _UNSET, ders: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if roots is not _UNSET:
            roots = ml.ml_copy(roots)
        if ders is not _UNSET:
            ders = ml.ml_copy(ders)
        hh = ml.ml_empty()
        u = ml.ml_empty()
        up = ml.ml_empty()
        n = ml.length(roots)
        s = ml.mod(n, 2)
        N = ml.ml_mrdivide(ml.ml_sub(n, s), 2)
        m = 30
        hh1 = ml.ones(ml.ml_add(m, 1), 1)
        u = ml.zeros(1, ml.ml_add(m, 1))
        up = ml.zeros(1, ml.ml_add(m, 1))
        for j in ml.ml_iter(ml.ml_colon(ml.ml_add(N, 1), ml.ml_sub(n, 1))):
            x = ml.ml_get(roots, j)
            h = ml.ml_sub(rk2_Herm(ml.ml_mrdivide(ml.pi, 2), ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), x, n), x)
            M = ml.ml_mrdivide(1, h)
            c1 = ml.ml_mrdivide(ml.ml_neg(ml.ml_sub(ml.ml_add(ml.ml_mtimes(2, n), 1), ml.ml_mpower(x, 2))), ml.ml_mpower(M, 2))
            c2 = ml.ml_rdivide(ml.ml_mtimes(2, x), ml.ml_mpower(M, 3))
            c3 = ml.ml_rdivide(1, ml.ml_mpower(M, 4))
            u = ml.ml_set_cow(u, 0, 1)
            u = ml.ml_set_cow(u, ml.ml_mrdivide(ml.ml_get(ders, j), M), 2)
            u = ml.ml_set_cow(u, ml.ml_mtimes(ml.ml_mtimes(0.5, c1), ml.ml_get(u, 1)), 3)
            u = ml.ml_set_cow(u, ml.ml_mrdivide(ml.ml_add(ml.ml_mtimes(c1, ml.ml_get(u, 2)), ml.ml_mtimes(c2, ml.ml_get(u, 1))), 6), 4)
            up = ml.ml_set_cow(up, ml.ml_get(u, 2), 1)
            up = ml.ml_set_cow(up, ml.ml_mtimes(ml.ml_mtimes(2, ml.ml_get(u, 3)), M), 2)
            up = ml.ml_set_cow(up, ml.ml_mtimes(ml.ml_mtimes(3, ml.ml_get(u, 4)), M), 3)
            up = ml.ml_set_cow(up, 0, ml.ml_add(m, 1))
            for k in ml.ml_iter(ml.ml_colon(2, ml.ml_sub(m, 2))):
                u = ml.ml_set_cow(u, ml.ml_mrdivide(ml.ml_add(ml.ml_add(ml.ml_mtimes(c1, ml.ml_get(u, ml.ml_add(k, 1))), ml.ml_mtimes(c2, ml.ml_get(u, k))), ml.ml_mtimes(c3, ml.ml_get(u, ml.ml_sub(k, 1)))), ml.ml_mtimes(ml.ml_add(k, 1), ml.ml_add(k, 2))), ml.ml_add(k, 3))
                up = ml.ml_set_cow(up, ml.ml_mtimes(ml.ml_mtimes(ml.ml_add(k, 2), ml.ml_get(u, ml.ml_add(k, 3))), M), ml.ml_add(k, 2))
            u = ml.ml_get(u, ml.ml_colon(ml.ml_add(m, 1), 1, ml.ml_neg(1)))
            up = ml.ml_get(up, ml.ml_colon(ml.ml_add(m, 1), 1, ml.ml_neg(1)))
            hh = hh1
            hh = ml.ml_set_cow(hh, M, ml.ml_end(hh, 0, 1))
            step = ml.inf
            l = 0
            z = ml.zeros(m, 1)
            while ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.abs(step), ml.eps)) and ml.ml_bool(ml.ml_lt(l, 10)))):
                l = ml.ml_add(l, 1)
                step = ml.ml_mrdivide(ml.ml_mtimes(u, hh), ml.ml_mtimes(up, hh))
                h = ml.ml_sub(h, step)
                hh = ml.ml_vertcat(M, ml.cumprod(ml.ml_add(ml.ml_mtimes(M, h), z)))
                hh = ml.ml_get(hh, ml.ml_colon(ml.ml_end(hh, 0, 1), 1, ml.ml_neg(1)))
            roots = ml.ml_set_cow(roots, ml.ml_add(x, h), ml.ml_add(j, 1))
            ders = ml.ml_set_cow(ders, ml.ml_mtimes(up, hh), ml.ml_add(j, 1))
        roots = ml.ml_set_cow(roots, ml.ml_neg(ml.ml_get(roots, ml.ml_colon(n, ml.ml_add(N, 1), ml.ml_neg(1)))), ml.ml_colon(1, ml.ml_add(N, s)))
        ders = ml.ml_set_cow(ders, ml.ml_get(ders, ml.ml_colon(n, ml.ml_add(N, 1), ml.ml_neg(1))), ml.ml_colon(1, ml.ml_add(N, s)))
        return ml.ml_return_n(_nargout, roots, ders)

def alg2_Herm(Hn0: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x1 = ml.ml_empty()
        d1 = ml.ml_empty()
        u = ml.ml_empty()
        up = ml.ml_empty()
        x1 = rk2_Herm(0, ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), 0, n)
        m = 30
        M = ml.ml_mrdivide(1, x1)
        u = ml.zeros(1, ml.ml_add(m, 1))
        up = ml.zeros(1, ml.ml_add(m, 1))
        u = ml.ml_set_cow(u, Hn0, 1)
        u = ml.ml_set_cow(u, ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(0.5), ml.ml_add(ml.ml_mtimes(2, n), 1)), ml.ml_get(u, 1)), ml.ml_mpower(M, 2)), 3)
        up = ml.ml_set_cow(up, 0, 1)
        up = ml.ml_set_cow(up, ml.ml_mtimes(ml.ml_mtimes(2, ml.ml_get(u, 3)), M), 2)
        for k in ml.ml_iter(ml.ml_colon(2, ml.ml_sub(m, 2), 2)):
            u = ml.ml_set_cow(u, ml.ml_mrdivide(ml.ml_add(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_neg(ml.ml_add(ml.ml_mtimes(2, n), 1)), ml.ml_get(u, ml.ml_add(k, 1))), ml.ml_mpower(M, 2)), ml.ml_mrdivide(ml.ml_get(u, ml.ml_sub(k, 1)), ml.ml_mpower(M, 4))), ml.ml_mtimes(ml.ml_add(k, 1), ml.ml_add(k, 2))), ml.ml_add(k, 3))
            up = ml.ml_set_cow(up, ml.ml_mtimes(ml.ml_mtimes(ml.ml_add(k, 2), ml.ml_get(u, ml.ml_add(k, 3))), M), ml.ml_add(k, 2))
        u = ml.ml_get(u, ml.ml_colon(ml.ml_add(m, 1), 1, ml.ml_neg(1)))
        up = ml.ml_get(up, ml.ml_colon(ml.ml_add(m, 1), 1, ml.ml_neg(1)))
        z = ml.zeros(m, 1)
        x1k = ml.ml_vertcat(M, ml.cumprod(ml.ml_add(ml.ml_mtimes(M, x1), z)))
        step = ml.inf
        l = 0
        while ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.abs(step), ml.eps)) and ml.ml_bool(ml.ml_lt(l, 10)))):
            l = ml.ml_add(l, 1)
            step = ml.ml_mrdivide(ml.ml_mtimes(u, x1k), ml.ml_mtimes(up, x1k))
            x1 = ml.ml_sub(x1, step)
            x1k = ml.ml_vertcat(1, ml.cumprod(ml.ml_add(ml.ml_mtimes(M, x1), z)))
            x1k = ml.ml_get(x1k, ml.ml_colon(ml.ml_end(x1k, 0, 1), 1, ml.ml_neg(1)))
        d1 = ml.ml_mtimes(up, x1k)
        return ml.ml_return_n(_nargout, x1, d1)

def rk2_Herm(t: Any = _UNSET, tn: Any = _UNSET, x: Any = _UNSET, n: Any = _UNSET) -> Any:
    m = 10
    h = ml.ml_mrdivide(ml.ml_sub(tn, t), m)
    for j in ml.ml_iter(ml.ml_colon(1, m)):
        k1 = ml.ml_mrdivide(ml.ml_neg(h), ml.ml_sub(ml.sqrt(ml.ml_sub(ml.ml_add(ml.ml_mtimes(2, n), 1), ml.ml_mpower(x, 2))), ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(0.5, x), ml.sin(ml.ml_mtimes(2, t))), ml.ml_sub(ml.ml_add(ml.ml_mtimes(2, n), 1), ml.ml_mpower(x, 2)))))
        t = ml.ml_add(t, h)
        k2 = ml.ml_mrdivide(ml.ml_neg(h), ml.ml_sub(ml.sqrt(ml.ml_sub(ml.ml_add(ml.ml_mtimes(2, n), 1), ml.ml_mpower(ml.ml_add(x, k1), 2))), ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(0.5, x), ml.sin(ml.ml_mtimes(2, t))), ml.ml_sub(ml.ml_add(ml.ml_mtimes(2, n), 1), ml.ml_mpower(ml.ml_add(x, k1), 2)))))
        x = ml.ml_add(x, ml.ml_mtimes(0.5, ml.ml_add(k1, k2)))
    return x

def hermpts_asy(n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, hermpts_asy0, n)
        x = _out_0
        w = _out_1
        v = _out_2
        if ml.ml_bool(ml.ml_eq(ml.mod(n, 2), 1)):
            x = ml.ml_vertcat(ml.ml_neg(ml.ml_get(x, ml.ml_colon(ml.ml_end(x, 0, 1), 1, ml.ml_neg(1)))), ml.ml_get(x, ml.ml_colon(2, ml.ml_end(x, 0, 1))))
            w = ml.ml_horzcat(ml.ml_get(w, ml.ml_colon(ml.ml_end(w, 0, 1), 1, ml.ml_neg(1))), ml.ml_get(w, ml.ml_colon(2, ml.ml_end(w, 0, 1))))
            w = ml.ml_mtimes(ml.ml_mrdivide(ml.sqrt(ml.pi), ml.sum(w)), w)
            v = ml.ml_vertcat(ml.ml_get(v, ml.ml_colon(ml.ml_end(v, 0, 1), 1, ml.ml_neg(1))), ml.ml_get(v, ml.ml_colon(2, ml.ml_end(v, 0, 1))))
            v = ml.ml_rdivide(v, ml.max(ml.abs(v)))
        else:
            x = ml.ml_vertcat(ml.ml_neg(ml.ml_get(x, ml.ml_colon(ml.ml_end(x, 0, 1), 1, ml.ml_neg(1)))), x)
            w = ml.ml_horzcat(ml.ml_get(w, ml.ml_colon(ml.ml_end(w, 0, 1), 1, ml.ml_neg(1))), w)
            w = ml.ml_mtimes(ml.ml_mrdivide(ml.sqrt(ml.pi), ml.sum(w)), w)
            v = ml.ml_vertcat(ml.ml_get(v, ml.ml_colon(ml.ml_end(v, 0, 1), 1, ml.ml_neg(1))), ml.ml_neg(v))
            v = ml.ml_rdivide(v, ml.max(ml.abs(v)))
        return ml.ml_return_n(_nargout, x, w, v)

def hermpts_asy0(n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        x0 = HermiteInitialGuesses(n)
        t0 = ml.ml_rdivide(x0, ml.sqrt(ml.ml_add(ml.ml_mtimes(2, n), 1)))
        theta0 = ml.acos(t0)
        for k in ml.ml_iter(ml.ml_colon(1, 20)):
            _out_0, _out_1 = ml.ml_call_nargout(2, hermpoly_asy_airy, n, theta0)
            val = _out_0
            dval = _out_1
            dt = ml.ml_rdivide(ml.ml_neg(val), ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(ml.sqrt(2), ml.sqrt(ml.ml_add(ml.ml_mtimes(2, n), 1))), dval), ml.sin(theta0)))
            theta0 = ml.ml_sub(theta0, dt)
            if ml.ml_bool(ml.ml_lt(ml.norm(dt, ml.inf), ml.ml_mrdivide(ml.sqrt(ml.eps), 10))):
                break
        t0 = ml.cos(theta0)
        x = ml.ml_mtimes(ml.sqrt(ml.ml_add(ml.ml_mtimes(2, n), 1)), t0)
        ders = ml.ml_add(ml.ml_times(x, val), ml.ml_mtimes(ml.sqrt(2), dval))
        w = ml.ml_ctranspose(ml.ml_rdivide(ml.exp(ml.ml_neg(ml.ml_power(x, 2))), ml.ml_power(ders, 2)))
        v = ml.ml_rdivide(ml.exp(ml.ml_mrdivide(ml.ml_neg(ml.ml_power(x, 2)), 2)), ders)
        return ml.ml_return_n(_nargout, x, w, v)

def hermpoly_asy_airy(n: Any = _UNSET, theta: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        val = ml.ml_empty()
        dval = ml.ml_empty()
        musq = ml.ml_add(ml.ml_mtimes(2, n), 1)
        cosT = ml.cos(theta)
        sinT = ml.sin(theta)
        sin2T = ml.ml_times(ml.ml_mtimes(2, cosT), sinT)
        eta = ml.ml_sub(ml.ml_mtimes(0.5, theta), ml.ml_mtimes(0.25, sin2T))
        chi = ml.ml_neg(ml.ml_power(ml.ml_mrdivide(ml.ml_mtimes(3, eta), 2), ml.ml_mrdivide(2, 3)))
        phi = ml.ml_power(ml.ml_rdivide(ml.ml_neg(chi), ml.ml_power(sinT, 2)), ml.ml_mrdivide(1, 4))
        const = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.sqrt(ml.pi)), ml.ml_mpower(musq, ml.ml_mrdivide(1, 6))), phi)
        Airy0 = ml.real(ml.airy(ml.ml_mtimes(ml.ml_power(musq, ml.ml_mrdivide(2, 3)), chi)))
        Airy1 = ml.real(ml.airy(1, ml.ml_mtimes(ml.ml_power(musq, ml.ml_mrdivide(2, 3)), chi)))
        a0 = 1
        b0 = 1
        a1 = ml.ml_mrdivide(15, 144)
        b1 = ml.ml_mtimes(ml.ml_mrdivide(ml.ml_neg(7), 5), a1)
        a2 = ml.ml_mrdivide(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(5, 7), 9), 11), 2), ml.ml_mpower(144, 2))
        b2 = ml.ml_mtimes(ml.ml_mrdivide(ml.ml_neg(13), 11), a2)
        a3 = ml.ml_mrdivide(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(7, 9), 11), 13), 15), 17), 6), ml.ml_mpower(144, 3))
        b3 = ml.ml_mtimes(ml.ml_mrdivide(ml.ml_neg(19), 17), a3)
        u0 = 1
        u1 = ml.ml_mrdivide(ml.ml_sub(ml.ml_power(cosT, 3), ml.ml_mtimes(6, cosT)), 24)
        u2 = ml.ml_mrdivide(ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_neg(9), ml.ml_power(cosT, 4)), ml.ml_mtimes(249, ml.ml_power(cosT, 2))), 145), 1152)
        u3 = ml.ml_mrdivide(ml.ml_sub(ml.ml_sub(ml.ml_sub(ml.ml_add(ml.ml_mtimes(ml.ml_neg(4042), ml.ml_power(cosT, 9)), ml.ml_mtimes(18189, ml.ml_power(cosT, 7))), ml.ml_mtimes(28287, ml.ml_power(cosT, 5))), ml.ml_mtimes(151995, ml.ml_power(cosT, 3))), ml.ml_mtimes(259290, cosT)), 414720)
        A0 = 1
        val = ml.ml_mtimes(A0, Airy0)
        B0 = ml.ml_rdivide(ml.ml_neg(ml.ml_add(ml.ml_times(ml.ml_mtimes(a0, ml.ml_power(phi, 6)), u1), ml.ml_mtimes(a1, u0))), ml.ml_power(chi, 2))
        val = ml.ml_add(val, ml.ml_rdivide(ml.ml_times(B0, Airy1), ml.ml_power(musq, ml.ml_mrdivide(4, 3))))
        A1 = ml.ml_rdivide(ml.ml_add(ml.ml_add(ml.ml_times(ml.ml_mtimes(b0, ml.ml_power(phi, 12)), u2), ml.ml_times(ml.ml_mtimes(b1, ml.ml_power(phi, 6)), u1)), ml.ml_mtimes(b2, u0)), ml.ml_power(chi, 3))
        val = ml.ml_add(val, ml.ml_mrdivide(ml.ml_times(A1, Airy0), ml.ml_power(musq, 2)))
        B1 = ml.ml_rdivide(ml.ml_neg(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_times(ml.ml_power(phi, 18), u3), ml.ml_times(ml.ml_mtimes(a1, ml.ml_power(phi, 12)), u2)), ml.ml_times(ml.ml_mtimes(a2, ml.ml_power(phi, 6)), u1)), ml.ml_mtimes(a3, u0))), ml.ml_power(chi, 5))
        val = ml.ml_add(val, ml.ml_rdivide(ml.ml_times(B1, Airy1), ml.ml_power(musq, ml.ml_add(ml.ml_mrdivide(4, 3), 2))))
        val = ml.ml_times(const, val)
        eta = ml.ml_sub(ml.ml_mtimes(0.5, theta), ml.ml_mtimes(0.25, sin2T))
        chi = ml.ml_neg(ml.ml_power(ml.ml_mrdivide(ml.ml_mtimes(3, eta), 2), ml.ml_mrdivide(2, 3)))
        phi = ml.ml_power(ml.ml_rdivide(ml.ml_neg(chi), ml.ml_power(sinT, 2)), ml.ml_mrdivide(1, 4))
        const = ml.ml_rdivide(ml.ml_mtimes(ml.sqrt(ml.ml_mtimes(2, ml.pi)), ml.ml_mpower(musq, ml.ml_mrdivide(1, 3))), phi)
        v0 = 1
        v1 = ml.ml_mrdivide(ml.ml_add(ml.ml_power(cosT, 3), ml.ml_mtimes(6, cosT)), 24)
        v2 = ml.ml_mrdivide(ml.ml_sub(ml.ml_sub(ml.ml_mtimes(15, ml.ml_power(cosT, 4)), ml.ml_mtimes(327, ml.ml_power(cosT, 2))), 143), 1152)
        v3 = ml.ml_mrdivide(ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_add(ml.ml_mtimes(259290, cosT), ml.ml_mtimes(238425, ml.ml_power(cosT, 3))), ml.ml_mtimes(36387, ml.ml_power(cosT, 5))), ml.ml_mtimes(18189, ml.ml_power(cosT, 7))), ml.ml_mtimes(4042, ml.ml_power(cosT, 9))), 414720)
        C0 = ml.ml_rdivide(ml.ml_neg(ml.ml_add(ml.ml_times(ml.ml_mtimes(b0, ml.ml_power(phi, 6)), v1), ml.ml_times(b1, v0))), chi)
        dval = ml.ml_mrdivide(ml.ml_times(C0, Airy0), ml.ml_power(musq, ml.ml_mrdivide(2, 3)))
        D0 = ml.ml_mtimes(a0, v0)
        dval = ml.ml_add(dval, ml.ml_mtimes(D0, Airy1))
        C1 = ml.ml_rdivide(ml.ml_neg(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_times(ml.ml_power(phi, 18), v3), ml.ml_times(ml.ml_mtimes(b1, ml.ml_power(phi, 12)), v2)), ml.ml_times(ml.ml_mtimes(b2, ml.ml_power(phi, 6)), v1)), ml.ml_mtimes(b3, v0))), ml.ml_power(chi, 4))
        dval = ml.ml_add(dval, ml.ml_mrdivide(ml.ml_times(C1, Airy0), ml.ml_power(musq, ml.ml_add(ml.ml_mrdivide(2, 3), 2))))
        D1 = ml.ml_rdivide(ml.ml_add(ml.ml_add(ml.ml_times(ml.ml_mtimes(a0, ml.ml_power(phi, 12)), v2), ml.ml_times(ml.ml_mtimes(a1, ml.ml_power(phi, 6)), v1)), ml.ml_mtimes(a2, v0)), ml.ml_power(chi, 3))
        dval = ml.ml_add(dval, ml.ml_mrdivide(ml.ml_times(D1, Airy1), ml.ml_power(musq, 2)))
        dval = ml.ml_times(const, dval)
        return ml.ml_return_n(_nargout, val, dval)

def HermiteInitialGuesses(n: Any = _UNSET) -> Any:
    x_init = ml.ml_empty()
    airyrts = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(ml.mod(n, 2), 1)):
        m = ml.ml_mrdivide(ml.ml_sub(n, 1), 2)
        bess = ml.ml_mtimes(ml.ml_ctranspose(ml.ml_colon(1, m)), ml.pi)
        a = 0.5
    else:
        m = ml.ml_mrdivide(n, 2)
        bess = ml.ml_mtimes(ml.ml_add(ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(m, 1))), 0.5), ml.pi)
        a = ml.ml_neg(0.5)
    nu = ml.ml_add(ml.ml_add(ml.ml_mtimes(4, m), ml.ml_mtimes(2, a)), 2)
    T = (lambda t: ml.ml_times(ml.ml_power(t, ml.ml_mrdivide(2, 3)), ml.ml_add(ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_add(1, ml.ml_mtimes(ml.ml_mrdivide(5, 48), ml.ml_power(t, ml.ml_neg(2)))), ml.ml_mtimes(ml.ml_mrdivide(5, 36), ml.ml_power(t, ml.ml_neg(4)))), ml.ml_mtimes(ml.ml_mrdivide(77125, 82944), ml.ml_power(t, ml.ml_neg(6)))), ml.ml_mtimes(ml.ml_mrdivide(108056875, 6967296), ml.ml_power(t, ml.ml_neg(8)))), ml.ml_mtimes(ml.ml_mrdivide(162375596875, 334430208), ml.ml_power(t, ml.ml_neg(10))))))
    airyrts = ml.ml_neg(ml.ml_get(T, ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(3, 8), ml.pi), ml.ml_sub(ml.ml_mtimes(4, ml.ml_ctranspose(ml.ml_colon(1, m))), 1))))
    airyrts_exact = ml.ml_vertcat(ml.ml_neg(2.338107410459762), ml.ml_neg(4.087949444130970), ml.ml_neg(5.520559828095555), ml.ml_neg(6.786708090071765), ml.ml_neg(7.944133587120863), ml.ml_neg(9.022650853340979), ml.ml_neg(10.040174341558084), ml.ml_neg(11.008524303733260), ml.ml_neg(11.936015563236262), ml.ml_neg(12.828776752865757))
    airyrts = ml.ml_set_cow(airyrts, airyrts_exact, ml.ml_colon(1, 10))
    x_init = ml.sqrt(ml.ml_sub(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(nu, ml.ml_mtimes(ml.ml_mtimes(ml.ml_mpower(2, ml.ml_mrdivide(2, 3)), airyrts), ml.ml_mpower(nu, ml.ml_mrdivide(1, 3)))), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(1, 5), ml.ml_mpower(2, ml.ml_mrdivide(4, 3))), ml.ml_power(airyrts, 2)), ml.ml_mpower(nu, ml.ml_mrdivide(ml.ml_neg(1), 3)))), ml.ml_mrdivide(ml.ml_sub(ml.ml_sub(ml.ml_mrdivide(11, 35), ml.ml_mpower(a, 2)), ml.ml_mtimes(ml.ml_mrdivide(12, 175), ml.ml_power(airyrts, 3))), nu)), ml.ml_mtimes(ml.ml_mtimes(ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(16, 1575), airyrts), ml.ml_mtimes(ml.ml_mrdivide(92, 7875), ml.ml_power(airyrts, 4))), ml.ml_mpower(2, ml.ml_mrdivide(2, 3))), ml.ml_mpower(nu, ml.ml_mrdivide(ml.ml_neg(5), 3)))), ml.ml_mtimes(ml.ml_mtimes(ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(15152, 3031875), ml.ml_power(airyrts, 5)), ml.ml_mtimes(ml.ml_mrdivide(1088, 121275), ml.ml_power(airyrts, 2))), ml.ml_mpower(2, ml.ml_mrdivide(1, 3))), ml.ml_mpower(nu, ml.ml_mrdivide(ml.ml_neg(7), 3)))))
    x_init_airy = ml.real(ml.ml_get(x_init, ml.ml_colon(ml.ml_end(x_init, 0, 1), 1, ml.ml_neg(1))))
    Tnk0 = ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 2), ml.ones(m, 1))
    nu = ml.ml_add(ml.ml_add(ml.ml_mtimes(4, m), ml.ml_mtimes(2, a)), 2)
    rhs = ml.ml_mtimes(ml.ml_rdivide(ml.ml_add(ml.ml_sub(ml.ml_mtimes(4, m), ml.ml_mtimes(4, ml.ml_ctranspose(ml.ml_colon(1, m)))), 3), nu), ml.pi)
    for k in ml.ml_iter(ml.ml_colon(1, 7)):
        val = ml.ml_sub(ml.ml_sub(Tnk0, ml.sin(Tnk0)), rhs)
        dval = ml.ml_sub(1, ml.cos(Tnk0))
        dTnk0 = ml.ml_rdivide(val, dval)
        Tnk0 = ml.ml_sub(Tnk0, dTnk0)
    tnk = ml.ml_power(ml.cos(ml.ml_mrdivide(Tnk0, 2)), 2)
    x_init_sin = ml.sqrt(ml.ml_sub(ml.ml_mtimes(nu, tnk), ml.ml_mrdivide(ml.ml_mrdivide(ml.ml_add(ml.ml_sub(ml.ml_sub(ml.ml_rdivide(5, ml.ml_mtimes(4, ml.ml_power(ml.ml_sub(1, tnk), 2))), ml.ml_rdivide(1, ml.ml_sub(1, tnk))), 1), ml.ml_mtimes(3, ml.ml_mpower(a, 2))), 3), nu)))
    p = ml.ml_add(0.4985, ml.eps)
    x_init = ml.ml_vertcat(ml.ml_get(x_init_sin, ml.ml_colon(1, ml.floor(ml.ml_mtimes(p, n)))), ml.ml_get(x_init_airy, ml.ml_colon(ml.ceil(ml.ml_mtimes(p, n)), ml.ml_end(x_init_airy, 0, 1))))
    if ml.ml_bool(ml.ml_eq(ml.mod(n, 2), 1)):
        x_init = ml.ml_vertcat(0, x_init)
        x_init = ml.ml_get(x_init, ml.ml_colon(1, ml.ml_add(m, 1)))
    else:
        x_init = ml.ml_get(x_init, ml.ml_colon(1, m))
    return x_init

def hermpts_rec(n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        dx = ml.ml_empty()
        x0 = HermiteInitialGuesses(n)
        x0 = ml.ml_times(x0, ml.sqrt(2))
        for kk in ml.ml_iter(ml.ml_colon(1, 10)):
            _out_0, _out_1 = ml.ml_call_nargout(2, hermpoly_rec, n, x0)
            val = _out_0
            dval = _out_1
            dx = ml.ml_rdivide(val, dval)
            dx = ml.ml_set_cow(dx, 0, ml.isnan(dx))
            x0 = ml.ml_sub(x0, dx)
            if ml.ml_bool(ml.ml_lt(ml.norm(dx, ml.inf), ml.sqrt(ml.eps))):
                break
        _out_0, _out_1 = ml.ml_call_nargout(2, hermpoly_rec, n, x0)
        dval = _out_1
        x = ml.ml_mrdivide(x0, ml.sqrt(2))
        w = ml.ml_ctranspose(ml.ml_rdivide(ml.exp(ml.ml_neg(ml.ml_power(x, 2))), ml.ml_power(dval, 2)))
        v = ml.ml_rdivide(ml.exp(ml.ml_mrdivide(ml.ml_neg(ml.ml_power(x, 2)), 2)), dval)
        if ml.ml_bool(ml.ml_eq(ml.mod(n, 2), 1)):
            x = ml.ml_vertcat(ml.ml_neg(ml.ml_get(x, ml.ml_colon(ml.ml_end(x, 0, 1), 1, ml.ml_neg(1)))), ml.ml_get(x, ml.ml_colon(2, ml.ml_end(x, 0, 1))))
            w = ml.ml_horzcat(ml.ml_get(w, ml.ml_colon(ml.ml_end(w, 0, 1), 1, ml.ml_neg(1))), ml.ml_get(w, ml.ml_colon(2, ml.ml_end(w, 0, 1))))
            w = ml.ml_mtimes(ml.ml_mrdivide(ml.sqrt(ml.pi), ml.sum(w)), w)
            v = ml.ml_vertcat(ml.ml_get(v, ml.ml_colon(ml.ml_end(v, 0, 1), 1, ml.ml_neg(1))), ml.ml_get(v, ml.ml_colon(2, ml.ml_end(v, 0, 1))))
            v = ml.ml_rdivide(v, ml.max(ml.abs(v)))
        else:
            x = ml.ml_vertcat(ml.ml_neg(ml.ml_get(x, ml.ml_colon(ml.ml_end(x, 0, 1), 1, ml.ml_neg(1)))), x)
            w = ml.ml_horzcat(ml.ml_get(w, ml.ml_colon(ml.ml_end(w, 0, 1), 1, ml.ml_neg(1))), w)
            w = ml.ml_mtimes(ml.ml_mrdivide(ml.sqrt(ml.pi), ml.sum(w)), w)
            v = ml.ml_vertcat(ml.ml_get(v, ml.ml_colon(ml.ml_end(v, 0, 1), 1, ml.ml_neg(1))), ml.ml_neg(v))
            v = ml.ml_rdivide(v, ml.max(ml.abs(v)))
        return ml.ml_return_n(_nargout, x, w, v)

def hermpoly_rec(n: Any = _UNSET, x0: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        val = ml.ml_empty()
        dval = ml.ml_empty()
        Hold = ml.exp(ml.ml_mrdivide(ml.ml_neg(ml.ml_power(x0, 2)), 4))
        H = ml.ml_times(x0, ml.exp(ml.ml_mrdivide(ml.ml_neg(ml.ml_power(x0, 2)), 4)))
        for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(n, 1))):
            Hnew = ml.ml_sub(ml.ml_rdivide(ml.ml_times(x0, H), ml.sqrt(ml.ml_add(k, 1))), ml.ml_rdivide(Hold, ml.sqrt(ml.ml_add(1, ml.ml_mrdivide(1, k)))))
            Hold = H
            H = Hnew
        val = Hnew
        dval = ml.ml_add(ml.ml_times(ml.ml_neg(x0), Hnew), ml.ml_mtimes(ml.ml_mpower(n, ml.ml_mrdivide(1, 2)), Hold))
        return ml.ml_return_n(_nargout, val, dval)
