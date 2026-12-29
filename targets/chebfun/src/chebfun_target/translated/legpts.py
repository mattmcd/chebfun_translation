"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/legpts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
besselroots = LazySymbol('chebfun_target.translated.besselroots', 'besselroots')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def legpts(n: Any = _UNSET, int: Any = _UNSET, meth: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (n, int, meth) if _a is not _UNSET])
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        t = ml.ml_empty()
        interval = ml.ml_horzcat(ml.ml_neg(1), 1)
        method = 'default'
        method_set = ml.ml_eq(_nargin, 3)
        if ml.ml_bool(ml.ml_gt(_nargin, 1)):
            if ml.ml_bool(ml.ml_eq(_nargin, 3)):
                interval = int
                method = meth
            elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
                if ml.ml_bool(ml.ischar(int)):
                    method = int
                    method_set = ml.true
                else:
                    interval = int
            validStrings = ml.ml_cell(('default', 'GW', 'ASY', 'REC'))
            if ml.ml_bool(ml.ml_not(ml.any(ml.strcmpi(method, validStrings)))):
                if ml.ml_bool(ml.strcmpi(method, 'GLR')):
                    ml.error('CHEBFUN:legpts:glr', 'The GLR algorithm is no longer supported.')
                ml.error('CHEBFUN:legpts:inputs', ml.ml_horzcat('Unrecognised input string: ', method))
            if ml.ml_bool(ml.ml_gt(ml.numel(interval), 2)):
                ml.warning('CHEBFUN:legpts:domain', 'Piecewise intervals are not supported and will be ignored.')
                interval = ml.ml_get(interval, ml.ml_horzcat(1, ml.ml_end(interval, 0, 1)))
        if ml.ml_bool(ml.any(ml.isinf(interval))):
            ml.error('CHEBFUN:legpts:interval', 'Unbounded intervals are not supported.')
        if ml.ml_bool(ml.ml_lt(n, 0)):
            ml.error('CHEBFUN:legpts:nNegative', 'First input should be a positive number.')
        elif ml.ml_bool(ml.ml_not((ml.ml_bool((ml.ml_bool(ml.isnumeric(n)) and ml.ml_bool(ml.isfinite(n)))) and ml.ml_bool(ml.ml_eq(n, ml.floor(n)))))):
            ml.error('CHEBFUN:legpts:nNonInteger', 'First input should be an integer.')
        elif ml.ml_bool(ml.ml_eq(n, 0)):
            x = ml.ml_empty()
            w = ml.ml_empty()
            v = ml.ml_empty()
            t = ml.ml_empty()
            return ml.ml_return_n(_nargout, x, w, v, t)
        elif ml.ml_bool(ml.ml_eq(n, 1)):
            x = ml.mean(interval)
            w = ml.diff(interval)
            v = 1
            t = ml.ml_mrdivide(ml.pi, 2)
            return ml.ml_return_n(_nargout, x, w, v, t)
        elif ml.ml_bool(ml.ml_eq(n, 2)):
            x0 = ml.ml_mrdivide(ml.ml_vertcat(ml.ml_neg(1), 1), ml.sqrt(3))
            x = ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(ml.diff(interval), 2), ml.ml_add(x0, 1)), ml.ml_get(interval, 1))
            w = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_horzcat(1, 1), ml.diff(interval)), 2)
            v = ml.ml_vertcat(1, ml.ml_neg(1))
            t = ml.acos(x0)
            return ml.ml_return_n(_nargout, x, w, v, t)
        if ml.ml_bool(ml.ml_le(n, 20)):
            method = 'rec'
            method_set = 1
        t = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(n, 100)) and ml.ml_bool(ml.ml_not(method_set)))) or ml.ml_bool(ml.strcmpi(method, 'rec')))):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, rec, n)
            x = _out_0
            w = _out_1
            v = _out_2
        elif ml.ml_bool(ml.strcmpi(method, 'GW')):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, gw, n)
            x = _out_0
            w = _out_1
            v = _out_2
        else:
            _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, asy, n, _nargout)
            x = _out_0
            w = _out_1
            v = _out_2
            t = _out_3
        if ml.ml_bool(ml.ml_gt(_nargout, 2)):
            v = ml.abs(v)
            v = ml.ml_rdivide(v, ml.max(v))
            v = ml.ml_set_cow(v, ml.ml_neg(ml.ml_get(v, ml.ml_colon(2, ml.ml_end(v, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(v, 0, 1), 2))
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargout, 4)) and ml.ml_bool(ml.isempty(t)))):
            t = ml.acos(x)
        if ml.ml_bool(ml.ml_not(ml.all(ml.ml_eq(interval, ml.ml_horzcat(ml.ml_neg(1), 1))))):
            dab = ml.diff(interval)
            x = ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_add(x, 1), 2), dab), ml.ml_get(interval, 1))
            w = ml.ml_mrdivide(ml.ml_mtimes(dab, w), 2)
        return ml.ml_return_n(_nargout, x, w, v, t)

def gw(n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        beta = ml.ml_rdivide(0.5, ml.sqrt(ml.ml_sub(1, ml.ml_power(ml.ml_mtimes(2, ml.ml_colon(1, ml.ml_sub(n, 1))), ml.ml_neg(2)))))
        T = ml.ml_add(ml.diag(beta, 1), ml.diag(beta, ml.ml_neg(1)))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.eig, T)
        V = _out_0
        D = _out_1
        x = ml.diag(D)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, x)
        x = _out_0
        i = _out_1
        w = ml.ml_mtimes(2, ml.ml_power(ml.ml_get(V, 1, i), 2))
        v = ml.ml_times(ml.sqrt(ml.ml_sub(1, ml.ml_power(x, 2))), ml.ml_ctranspose(ml.abs(ml.ml_get(V, 1, i))))
        ii = ml.ml_colon(1, ml.floor(ml.ml_mrdivide(n, 2)))
        x = ml.ml_get(x, ii)
        w = ml.ml_get(w, ii)
        vmid = ml.ml_get(v, ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1))
        v = ml.ml_get(v, ii)
        if ml.ml_bool(ml.mod(n, 2)):
            x = ml.ml_vertcat(x, 0, ml.ml_neg(ml.ml_get(x, ml.ml_colon(ml.ml_end(x, 0, 1), 1, ml.ml_neg(1)))))
            w = ml.ml_horzcat(w, ml.ml_sub(2, ml.sum(ml.ml_mtimes(2, w))), ml.ml_get(w, ml.ml_colon(ml.ml_end(w, 0, 1), 1, ml.ml_neg(1))))
            v = ml.ml_vertcat(v, vmid, ml.ml_get(v, ml.ml_colon(ml.ml_end(v, 0, 1), 1, ml.ml_neg(1))))
        else:
            x = ml.ml_vertcat(x, ml.ml_neg(ml.ml_get(x, ml.ml_colon(ml.ml_end(x, 0, 1), 1, ml.ml_neg(1)))))
            w = ml.ml_horzcat(w, ml.ml_get(w, ml.ml_colon(ml.ml_end(w, 0, 1), 1, ml.ml_neg(1))))
            v = ml.ml_vertcat(v, ml.ml_get(v, ml.ml_colon(ml.ml_end(v, 0, 1), 1, ml.ml_neg(1))))
        return ml.ml_return_n(_nargout, x, w, v)

def rec(n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        if ml.ml_bool(ml.mod(n, 2)):
            s = 1
        else:
            s = 0
        k = ml.ml_transpose(ml.ml_colon(ml.ml_mrdivide(ml.ml_add(n, s), 2), 1, ml.ml_neg(1)))
        theta = ml.ml_mrdivide(ml.ml_mtimes(ml.pi, ml.ml_sub(ml.ml_mtimes(4, k), 1)), ml.ml_add(ml.ml_mtimes(4, n), 2))
        x = ml.ml_times(ml.ml_sub(ml.ml_sub(1, ml.ml_mrdivide(ml.ml_sub(n, 1), ml.ml_mtimes(8, ml.ml_mpower(n, 3)))), ml.ml_mtimes(ml.ml_mrdivide(1, ml.ml_mtimes(384, ml.ml_mpower(n, 4))), ml.ml_sub(39, ml.ml_rdivide(28, ml.ml_power(ml.sin(theta), 2))))), ml.cos(theta))
        Pm2 = 1
        Pm1 = x
        PPm2 = 0
        PPm1 = 1
        dx = ml.inf
        counter = 0
        while ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.norm(dx, ml.inf), ml.eps)) and ml.ml_bool(ml.ml_lt(counter, 10)))):
            counter = ml.ml_add(counter, 1)
            for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(n, 1))):
                P = ml.ml_mrdivide(ml.ml_sub(ml.ml_times(ml.ml_mtimes(ml.ml_add(ml.ml_mtimes(2, k), 1), Pm1), x), ml.ml_mtimes(k, Pm2)), ml.ml_add(k, 1))
                Pm2 = Pm1
                Pm1 = P
                PP = ml.ml_mrdivide(ml.ml_sub(ml.ml_mtimes(ml.ml_add(ml.ml_mtimes(2, k), 1), ml.ml_add(Pm2, ml.ml_times(x, PPm1))), ml.ml_mtimes(k, PPm2)), ml.ml_add(k, 1))
                PPm2 = PPm1
                PPm1 = PP
            dx = ml.ml_rdivide(ml.ml_neg(P), PP)
            x = ml.ml_add(x, dx)
            Pm2 = 1
            Pm1 = x
            PPm2 = 0
            PPm1 = 1
        for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(n, 1))):
            P = ml.ml_mrdivide(ml.ml_sub(ml.ml_times(ml.ml_mtimes(ml.ml_add(ml.ml_mtimes(2, k), 1), Pm1), x), ml.ml_mtimes(k, Pm2)), ml.ml_add(k, 1))
            Pm2 = Pm1
            Pm1 = P
            PP = ml.ml_mrdivide(ml.ml_sub(ml.ml_mtimes(ml.ml_add(ml.ml_mtimes(2, k), 1), ml.ml_add(Pm2, ml.ml_times(x, PPm1))), ml.ml_mtimes(k, PPm2)), ml.ml_add(k, 1))
            PPm2 = PPm1
            PPm1 = PP
        x = ml.ml_vertcat(ml.ml_neg(ml.ml_get(x, ml.ml_colon(ml.ml_end(x, 0, 1), ml.ml_add(1, s), ml.ml_neg(1)))), x)
        ders = ml.ml_vertcat(ml.ml_get(PP, ml.ml_colon(ml.ml_end(PP, 0, 1), ml.ml_add(1, s), ml.ml_neg(1))), PP)
        w = ml.ml_rdivide(2, ml.ml_ctranspose(ml.ml_times(ml.ml_sub(1, ml.ml_power(x, 2)), ml.ml_power(ders, 2))))
        v = ml.ml_rdivide(1, ders)
        return ml.ml_return_n(_nargout, x, w, v)

def asy(n: Any = _UNSET, nout: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        t = ml.ml_empty()
        def legpts_nodes() -> Any:
            nonlocal a3, a5, u4
            _nargout = ml.nargout()
            with ml.nargout_context(1):
                x = ml.ml_empty()
                t = ml.ml_empty()
                F0 = a
                F1 = ml.ml_rdivide(ml.ml_mtimes(ml.ml_mrdivide(1, 8), ml.ml_sub(ml.ml_times(u, a), 1)), a)
                if ml.ml_bool(ml.ml_lt(n, 1e4)):
                    a3 = ml.ml_power(a, 3)
                    F2 = ml.ml_rdivide(ml.ml_mtimes(ml.ml_mrdivide(1, 384), ml.ml_sub(ml.ml_add(ml.ml_times(ml.ml_mtimes(6, a2), ml.ml_add(1, u2)), 25), ml.ml_times(ml.ml_times(u, ml.ml_add(ml.ml_mtimes(31, u2), 33)), a3))), a3)
                else:
                    F2 = 0
                if ml.ml_bool(ml.ml_lt(n, 1e3)):
                    u4 = ml.ml_power(u, 4)
                    a5 = ml.ml_power(a, 5)
                    R30 = ml.ml_mrdivide(ml.ml_times(u, ml.ml_add(ml.ml_add(2595, ml.ml_mtimes(6350, u2)), ml.ml_mtimes(3779, u4))), 15360)
                    R31 = ml.ml_mrdivide(ml.ml_neg(ml.ml_add(ml.ml_mtimes(31, u2), 11)), 1024)
                    R32 = ml.ml_mrdivide(u, 512)
                    R33 = ml.ml_mrdivide(ml.ml_neg(25), 3072)
                    R35 = ml.ml_mrdivide(ml.ml_neg(1073), 5120)
                    F3 = ml.ml_add(ml.ml_add(R30, ml.ml_rdivide(R35, a5)), ml.ml_times(ml.ml_add(1, u2), ml.ml_add(ml.ml_add(ml.ml_rdivide(R31, a), ml.ml_rdivide(R32, a2)), ml.ml_rdivide(R33, a3))))
                else:
                    F3 = 0
                t = ml.ml_add(ml.ml_add(ml.ml_add(F0, ml.ml_mtimes(F1, ml.ml_mpower(vn, 2))), ml.ml_mtimes(F2, ml.ml_mpower(vn, 4))), ml.ml_mtimes(F3, ml.ml_mpower(vn, 6)))
                x = ml.cos(t)
                return ml.ml_return_n(_nargout, x, t)

        def legpts_weights() -> Any:
            nonlocal Jk2, a3, a4, a5, a6, u3, u4, u5, u6
            w = ml.ml_empty()
            W0 = 1
            W1 = ml.ml_rdivide(ml.ml_mtimes(ml.ml_mrdivide(1, 8), ml.ml_sub(ml.ml_add(ua, a2), 1)), ml.ml_power(a, 2))
            if ml.ml_bool(ml.ml_lt(n, 1e4)):
                a3 = ml.ml_power(a, 3)
                a4 = ml.ml_power(a2, 2)
                u4 = ml.ml_power(u, 4)
                W2 = ml.ml_rdivide(ml.ml_mtimes(ml.ml_mrdivide(1, 384), ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_sub(81, ml.ml_mtimes(31, ua)), ml.ml_times(ml.ml_mtimes(3, ml.ml_sub(1, ml.ml_mtimes(2, u2))), a2)), ml.ml_times(ml.ml_mtimes(6, u), a3)), ml.ml_times(ml.ml_add(ml.ml_add(27, ml.ml_mtimes(84, u2)), ml.ml_mtimes(56, u4)), a4))), a4)
            else:
                W2 = 0
            if ml.ml_bool(ml.ml_lt(n, 1e3)):
                u3 = ml.ml_power(u, 3)
                u5 = ml.ml_power(u, 5)
                u6 = ml.ml_power(u3, 2)
                a5 = ml.ml_power(a, 5)
                a6 = ml.ml_power(a3, 2)
                Q30 = ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(187, 96), u4), ml.ml_mtimes(ml.ml_mrdivide(295, 256), u2)), ml.ml_mtimes(ml.ml_mrdivide(151, 160), u6)), ml.ml_mrdivide(153, 1024))
                Q31 = ml.ml_sub(ml.ml_sub(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_neg(119), 768), ml.ml_power(u, 3)), ml.ml_mtimes(ml.ml_mrdivide(35, 384), u5)), ml.ml_mtimes(ml.ml_mrdivide(65, 1024), u))
                Q32 = ml.ml_add(ml.ml_add(ml.ml_mrdivide(5, 512), ml.ml_mtimes(ml.ml_mrdivide(7, 384), u4)), ml.ml_mtimes(ml.ml_mrdivide(15, 512), u2))
                Q33 = ml.ml_sub(ml.ml_mrdivide(u3, 512), ml.ml_mtimes(ml.ml_mrdivide(13, 1536), u))
                Q34 = ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_neg(7), 384), ml.ml_power(u, 2)), ml.ml_mrdivide(53, 3072))
                Q35 = ml.ml_mtimes(ml.ml_mrdivide(3749, 15360), u)
                Q36 = ml.ml_mrdivide(ml.ml_neg(1125), 1024)
                W3 = ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(Q30, ml.ml_rdivide(Q31, a)), ml.ml_rdivide(Q32, a2)), ml.ml_rdivide(Q33, a3)), ml.ml_rdivide(Q34, a4)), ml.ml_rdivide(Q35, a5)), ml.ml_rdivide(Q36, a6))
            else:
                W3 = 0
            Jk2 = bessel12atj0k(m)
            w = ml.ml_rdivide(2, ml.ml_times(ml.ml_times(ml.ml_mrdivide(Jk2, ml.ml_power(vn, 2)), ml.ml_rdivide(a, ml.sin(a))), ml.ml_add(ml.ml_add(ml.ml_add(W0, ml.ml_mtimes(W1, ml.ml_mpower(vn, 2))), ml.ml_mtimes(W2, ml.ml_mpower(vn, 4))), ml.ml_mtimes(W3, ml.ml_mpower(vn, 6)))))
            return w

        m = ml.ceil(ml.ml_mrdivide(n, 2))
        jk = besselroots(0, m)
        vn = ml.ml_rdivide(1, ml.ml_add(n, 0.5))
        a = ml.ml_mtimes(jk, vn)
        u = ml.cot(a)
        ua = ml.ml_times(u, a)
        u2 = ml.ml_power(u, 2)
        a2 = ml.ml_power(a, 2)
        Jk2 = ml.ml_empty()
        u3 = ml.ml_empty()
        a3 = ml.ml_empty()
        u4 = ml.ml_empty()
        a4 = ml.ml_empty()
        u5 = ml.ml_empty()
        a5 = ml.ml_empty()
        u6 = ml.ml_empty()
        a6 = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, legpts_nodes)
        x = _out_0
        t = _out_1
        if ml.ml_bool(ml.ml_gt(nout, 1)):
            w = legpts_weights()
        else:
            w = ml.ml_empty()
        if ml.ml_bool(ml.ml_gt(nout, 2)):
            v = ml.ml_rdivide(ml.sin(t), ml.sqrt(ml.ml_rdivide(2, w)))
            v = ml.ml_rdivide(v, ml.ml_get(v, ml.ml_end(v, 0, 1)))
        else:
            v = ml.ml_empty()
        if ml.ml_bool(ml.ml_not(ml.mod(n, 2))):
            x = ml.ml_vertcat(ml.ml_neg(x), ml.ml_get(x, ml.ml_colon(ml.ml_end(x, 0, 1), 1, ml.ml_neg(1))))
            w = ml.ml_transpose(ml.ml_vertcat(w, ml.ml_get(w, ml.ml_colon(ml.ml_end(w, 0, 1), 1, ml.ml_neg(1)))))
            v = ml.ml_vertcat(v, ml.ml_get(v, ml.ml_colon(ml.ml_end(v, 0, 1), 1, ml.ml_neg(1))))
            t = ml.ml_vertcat(ml.ml_sub(ml.pi, t), ml.ml_get(t, ml.ml_colon(ml.ml_end(t, 0, 1), 1, ml.ml_neg(1))))
        else:
            x = ml.ml_vertcat(ml.ml_neg(ml.ml_get(x, ml.ml_colon(1, ml.ml_sub(ml.ml_end(x, 0, 1), 1)))), 0, ml.ml_get(x, ml.ml_colon(ml.ml_sub(ml.ml_end(x, 0, 1), 1), 1, ml.ml_neg(1))))
            w = ml.ml_transpose(ml.ml_vertcat(ml.ml_get(w, ml.ml_colon(1, ml.ml_end(w, 0, 1))), ml.ml_get(w, ml.ml_colon(ml.ml_sub(ml.ml_end(w, 0, 1), 1), 1, ml.ml_neg(1)))))
            v = ml.ml_vertcat(ml.ml_get(v, ml.ml_colon(1, ml.ml_end(v, 0, 1))), ml.ml_get(v, ml.ml_colon(ml.ml_sub(ml.ml_end(v, 0, 1), 1), 1, ml.ml_neg(1))))
            t = ml.ml_vertcat(ml.ml_sub(ml.pi, t), ml.ml_get(t, ml.ml_colon(ml.ml_sub(ml.ml_end(t, 0, 1), 1), 1, ml.ml_neg(1))))
        return ml.ml_return_n(_nargout, x, w, v, t)

def bessel12atj0k(m: Any = _UNSET) -> Any:
    Jk2 = ml.ml_empty()
    Jk2 = ml.zeros(m, 1)
    Jk2 = ml.ml_set_cow(Jk2, ml.ml_vertcat(0.2695141239419169, 0.1157801385822037, 0.07368635113640822, 0.05403757319811628, 0.04266142901724309, 0.03524210349099610, 0.03002107010305467, 0.02614739149530809, 0.02315912182469139, 0.02078382912226786), ml.ml_colon(1, 10))
    if ml.ml_bool(ml.ml_le(m, 10)):
        Jk2 = ml.ml_get(Jk2, ml.ml_colon(1, m))
        return Jk2
    k = ml.ml_transpose(ml.ml_colon(11, m))
    ak = ml.ml_mtimes(ml.pi, ml.ml_sub(k, 0.25))
    ak2inv = ml.ml_power(ml.ml_rdivide(1, ak), 2)
    c = ml.ml_horzcat(ml.ml_mrdivide(ml.ml_neg(171497088497), 15206400), ml.ml_mrdivide(461797, 1152), ml.ml_mrdivide(ml.ml_neg(172913), 8064), ml.ml_mrdivide(151, 80), ml.ml_mrdivide(ml.ml_neg(7), 24), 0, 2)
    Jk2 = ml.ml_set_cow(Jk2, ml.ml_times(ml.ml_rdivide(1, ml.ml_mtimes(ml.pi, ak)), ml.ml_add(ml.ml_get(c, 7), ml.ml_times(ml.ml_power(ak2inv, 2), ml.ml_add(ml.ml_get(c, 5), ml.ml_times(ak2inv, ml.ml_add(ml.ml_get(c, 4), ml.ml_times(ak2inv, ml.ml_add(ml.ml_get(c, 3), ml.ml_times(ak2inv, ml.ml_add(ml.ml_get(c, 2), ml.ml_times(ak2inv, ml.ml_get(c, 1)))))))))))), k)
    return Jk2
