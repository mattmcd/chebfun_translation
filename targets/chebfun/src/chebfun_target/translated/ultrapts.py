"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/ultrapts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bary = LazySymbol('chebfun_target.translated.bary', 'bary')
besselroots = LazySymbol('chebfun_target.translated.besselroots', 'besselroots')
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
gammaratio = LazySymbol('chebfun_target.translated.gammaratio', 'gammaratio')
legpts = LazySymbol('chebfun_target.translated.legpts', 'legpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def ultrapts(n: Any = _UNSET, lambda_: Any = _UNSET, int: Any = _UNSET, meth: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (n, lambda_, int, meth) if _a is not _UNSET])
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        t = ml.ml_empty()
        interval = ml.ml_horzcat(ml.ml_neg(1), 1)
        method = 'default'
        method_set = 0
        if ml.ml_bool(ml.ml_le(lambda_, ml.ml_neg(0.5))):
            ml.error('CHEBFUN:ultrapts:sizeLAMBDA', 'LAMBDA must be greater than -1/2.')
        elif ml.ml_bool(ml.ml_ge(lambda_, 30)):
            ml.warning('CHEBFUN:ultrapts:largeLAMBDA', 'LAMBDA >= 30. Results may not be accurate.')
        if ml.ml_bool(ml.ml_gt(_nargin, 2)):
            if ml.ml_bool(ml.ml_eq(_nargin, 4)):
                interval = int
                method = meth
                method_set = 1
            elif ml.ml_bool(ml.ml_eq(_nargin, 3)):
                if ml.ml_bool(ml.ischar(int)):
                    method = int
                    method_set = 1
                else:
                    interval = int
            validStrings = ml.ml_cell(('default', 'GW', 'ASY', 'REC'))
            if ml.ml_bool(ml.ml_not(ml.any(ml.strcmpi(method, validStrings)))):
                ml.error('CHEBFUN:ultrapts:inputs', ml.ml_horzcat('Unrecognised input string: ', method))
            if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.any(ml.isinf(interval))) or ml.ml_bool(ml.ml_ne(ml.numel(interval), 2)))) or ml.ml_bool(ml.ml_ge(ml.ml_get(interval, 1), ml.ml_get(interval, 2))))):
                ml.error('CHEBFUN:ultrapts:inputs', 'Interval invalid.')
        if ml.ml_bool(ml.ml_lt(n, 0)):
            ml.error('CHEBFUN:ultrapts:n', 'First input should be positive number.')
        elif ml.ml_bool(ml.ml_eq(n, 0)):
            x = ml.ml_empty()
            w = ml.ml_empty()
            v = ml.ml_empty()
            t = ml.ml_empty()
            return ml.ml_return_n(_nargout, x, w, v, t)
        elif ml.ml_bool(ml.ml_eq(n, 1)):
            x = 0
            w = ml.ml_mtimes(ml.sqrt(ml.pi), ml.exp(ml.ml_sub(ml.gammaln(ml.ml_add(lambda_, 0.5)), ml.gammaln(ml.ml_add(lambda_, 1)))))
            v = 1
            t = 1
            _out_0, _out_1 = ml.ml_call_nargout(2, rescale, x, w, interval, lambda_)
            x = _out_0
            w = _out_1
            return ml.ml_return_n(_nargout, x, w, v, t)
        elif ml.ml_bool(ml.ml_eq(n, 2)):
            x = ml.ml_mrdivide(ml.ml_vertcat(ml.ml_neg(1), 1), ml.sqrt(ml.ml_mtimes(2, ml.ml_add(1, lambda_))))
            w = ml.ml_mtimes(ml.sqrt(ml.pi), ml.exp(ml.ml_sub(ml.gammaln(ml.ml_add(lambda_, 0.5)), ml.gammaln(ml.ml_add(lambda_, 1)))))
            w = ml.ml_mrdivide(ml.ml_horzcat(w, w), 2)
            v = ml.ml_vertcat(1, ml.ml_neg(1))
            t = ml.acos(x)
            _out_0, _out_1 = ml.ml_call_nargout(2, rescale, x, w, interval, lambda_)
            x = _out_0
            w = _out_1
            return ml.ml_return_n(_nargout, x, w, v, t)
        if ml.ml_bool(ml.ml_eq(lambda_, 0)):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpts, n, interval, 1)
            x = _out_0
            v = _out_2
            w = ml.repmat(ml.ml_mrdivide(ml.pi, n), 1, n)
            _out_0, _out_1 = ml.ml_call_nargout(2, rescale, x, w, interval, lambda_)
            w = _out_1
            t = ml.acos(x)
            return ml.ml_return_n(_nargout, x, w, v, t)
        elif ml.ml_bool(ml.ml_eq(lambda_, 1)):
            x = chebpts(ml.ml_add(n, 2), 2)
            x = ml.ml_get(x, ml.ml_colon(2, ml.ml_add(n, 1)))
            w = ml.ml_mtimes(ml.ml_mrdivide(ml.pi, ml.ml_add(n, 1)), ml.ml_ctranspose(ml.ml_sub(1, ml.ml_power(x, 2))))
            t = ml.acos(x)
            v = ml.ml_sub(1, ml.ml_power(x, 2))
            v = ml.ml_set_cow(v, ml.ml_neg(ml.ml_get(v, ml.ml_colon(2, ml.ml_end(v, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(v, 0, 1), 2))
            _out_0, _out_1 = ml.ml_call_nargout(2, rescale, x, w, interval, lambda_)
            x = _out_0
            w = _out_1
            return ml.ml_return_n(_nargout, x, w, v, t)
        elif ml.ml_bool(ml.ml_eq(lambda_, 0.5)):
            _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, legpts, n, method)
            x = _out_0
            w = _out_1
            v = _out_2
            t = _out_3
            _out_0, _out_1 = ml.ml_call_nargout(2, rescale, x, w, interval, lambda_)
            x = _out_0
            w = _out_1
            return ml.ml_return_n(_nargout, x, w, v, t)
        t = ml.ml_empty()
        if ml.ml_bool(ml.ml_le(lambda_, 3)):
            if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(n, 100)) and ml.ml_bool(ml.ml_not(method_set)))) or ml.ml_bool(ml.strcmpi(method, 'rec')))):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, rec, n, lambda_)
                x = _out_0
                w = _out_1
                v = _out_2
            elif ml.ml_bool(ml.strcmpi(method, 'GW')):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, gw, n, lambda_)
                x = _out_0
                w = _out_1
                v = _out_2
            else:
                _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, asy, n, lambda_)
                x = _out_0
                w = _out_1
                v = _out_2
                t = _out_3
        elif ml.ml_bool(ml.ml_le(lambda_, 8)):
            if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(n, 500)) and ml.ml_bool(ml.ml_not(method_set)))) or ml.ml_bool(ml.strcmpi(method, 'rec')))):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, rec, n, lambda_)
                x = _out_0
                w = _out_1
                v = _out_2
            elif ml.ml_bool(ml.strcmpi(method, 'GW')):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, gw, n, lambda_)
                x = _out_0
                w = _out_1
                v = _out_2
            else:
                _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, asy, n, lambda_)
                x = _out_0
                w = _out_1
                v = _out_2
                t = _out_3
        elif ml.ml_bool(ml.ml_le(lambda_, 13)):
            if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(n, 1000)) and ml.ml_bool(ml.ml_not(method_set)))) or ml.ml_bool(ml.strcmpi(method, 'rec')))):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, rec, n, lambda_)
                x = _out_0
                w = _out_1
                v = _out_2
            elif ml.ml_bool(ml.strcmpi(method, 'GW')):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, gw, n, lambda_)
                x = _out_0
                w = _out_1
                v = _out_2
            else:
                _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, asy, n, lambda_)
                x = _out_0
                w = _out_1
                v = _out_2
                t = _out_3
        elif ml.ml_bool(ml.ml_le(lambda_, 20)):
            if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(n, 2000)) and ml.ml_bool(ml.ml_not(method_set)))) or ml.ml_bool(ml.strcmpi(method, 'rec')))):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, rec, n, lambda_)
                x = _out_0
                w = _out_1
                v = _out_2
            elif ml.ml_bool(ml.strcmpi(method, 'GW')):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, gw, n, lambda_)
                x = _out_0
                w = _out_1
                v = _out_2
            else:
                _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, asy, n, lambda_)
                x = _out_0
                w = _out_1
                v = _out_2
                t = _out_3
        else:
            if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(n, 3000)) and ml.ml_bool(ml.ml_not(method_set)))) or ml.ml_bool(ml.strcmpi(method, 'rec')))):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, rec, n, lambda_)
                x = _out_0
                w = _out_1
                v = _out_2
            elif ml.ml_bool(ml.strcmpi(method, 'GW')):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, gw, n, lambda_)
                x = _out_0
                w = _out_1
                v = _out_2
            else:
                _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, asy, n, lambda_)
                x = _out_0
                w = _out_1
                v = _out_2
                t = _out_3
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargout, 4)) and ml.ml_bool(ml.isempty(t)))):
            t = ml.acos(x)
        _out_0, _out_1 = ml.ml_call_nargout(2, rescale, x, w, interval, lambda_)
        x = _out_0
        w = _out_1
        v = ml.abs(v)
        v = ml.ml_set_cow(v, ml.ml_neg(ml.ml_get(v, ml.ml_colon(2, ml.ml_end(v, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(v, 0, 1), 2))
        v = ml.ml_rdivide(v, ml.max(ml.abs(v)))
        return ml.ml_return_n(_nargout, x, w, v, t)

def rescale(x: Any = _UNSET, w: Any = _UNSET, interval: Any = _UNSET, lambda_: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if ml.ml_bool(ml.ml_not(ml.all(ml.ml_eq(interval, ml.ml_horzcat(ml.ml_neg(1), 1))))):
            dab = ml.diff(interval)
            x = ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_add(x, 1), 2), dab), ml.ml_get(interval, 1))
            w = ml.ml_mtimes(ml.ml_mpower(ml.ml_mtimes(0.5, dab), ml.ml_mtimes(2, lambda_)), w)
        return ml.ml_return_n(_nargout, x, w)

def gw(n: Any = _UNSET, lambda_: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        i = ml.ml_ctranspose(ml.ml_colon(1, ml.ml_sub(n, 1)))
        bb = ml.ml_mtimes(0.5, ml.sqrt(ml.ml_rdivide(ml.ml_rdivide(ml.ml_times(i, ml.ml_sub(ml.ml_add(i, ml.ml_mtimes(2, lambda_)), 1)), ml.ml_add(i, lambda_)), ml.ml_sub(ml.ml_add(i, lambda_), 1))))
        TT = ml.ml_add(ml.diag(bb, 1), ml.diag(bb, ml.ml_neg(1)))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.eig, TT)
        V = _out_0
        x = _out_1
        x = ml.diag(x)
        w = ml.ml_mtimes(ml.ml_power(ml.ml_get(V, 1, ml.ML_COLON), 2), ml.ml_mtimes(ml.ml_mpower(2, ml.ml_mtimes(2, lambda_)), ml.exp(ml.ml_sub(ml.ml_mtimes(2, ml.gammaln(ml.ml_add(lambda_, 0.5))), ml.gammaln(ml.ml_add(ml.ml_mtimes(2, lambda_), 1))))))
        v = ml.ml_times(ml.sqrt(ml.ml_sub(1, ml.ml_power(x, 2))), ml.ml_ctranspose(ml.abs(ml.ml_get(V, 1, ml.ML_COLON))))
        return ml.ml_return_n(_nargout, x, w, v)

def rec(n: Any = _UNSET, lambda_: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        r1 = ml.ml_empty()
        r2 = ml.ml_empty()
        lam2 = ml.ml_add(lambda_, lambda_)
        m = ml.floor(ml.ml_mtimes(0.5, ml.ml_add(n, 1)))
        k = ml.ml_transpose(ml.ml_colon(1, m))
        theta = ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(k, ml.ml_mtimes(ml.ml_sub(1, lambda_), 0.5)), ml.ml_add(n, lambda_)), ml.pi)
        x0 = ml.cos(theta)
        cos2 = ml.ml_times(x0, x0)
        x = ml.cos(ml.ml_add(theta, ml.ml_times(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(lambda_, ml.ml_sub(1, lambda_)), ml.ml_mtimes(2, ml.ml_mpower(ml.ml_add(n, lambda_), 2))), ml.ml_sub(1, ml.ml_rdivide(ml.ml_add(6, ml.ml_mtimes(ml.ml_mtimes(lambda_, ml.ml_sub(1, lambda_)), ml.ml_sub(9, ml.ml_mtimes(2, cos2)))), ml.ml_mtimes(ml.ml_mtimes(12, ml.ml_mpower(ml.ml_add(n, lambda_), 2)), ml.ml_sub(1, cos2))))), ml.cot(theta))))
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(lambda_, 0)) and ml.ml_bool(ml.ml_lt(lambda_, 1)))):
            if ml.ml_bool(ml.ml_gt(x, x0)):
                x = x0
        elif ml.ml_bool(ml.ml_gt(n, 21)):
            Lam = ml.ml_mtimes(lambda_, ml.ml_sub(1, lambda_))
            N = ml.sqrt(ml.ml_add(ml.ml_mpower(ml.ml_add(n, lambda_), 2), ml.ml_mrdivide(ml.ml_mtimes(lambda_, ml.ml_sub(1, lambda_)), 3)))
            bz = besselroots(ml.ml_sub(lambda_, 0.5), 10)
            x = ml.ml_set_cow(x, ml.cos(ml.ml_sub(ml.ml_mrdivide(bz, N), ml.ml_mrdivide(ml.ml_times(ml.ml_mrdivide(Lam, 90), ml.ml_add(ml.ml_power(bz, 3), ml.ml_times(ml.ml_mtimes(2, ml.ml_sub(ml.ml_sub(ml.ml_mpower(lambda_, 2), lambda_), 0.75)), bz))), ml.ml_mpower(N, 5)))), ml.ml_colon(1, 10))
        dx = ml.inf
        counter = 0
        r1 = ml.zeros(n, 1)
        r2 = r1
        for k in ml.ml_iter(ml.ml_colon(1, n)):
            r1 = ml.ml_set_cow(r1, ml.ml_mrdivide(ml.ml_mtimes(2, ml.ml_add(ml.ml_sub(k, 1), lambda_)), k), k)
            r2 = ml.ml_set_cow(r2, ml.ml_mrdivide(ml.ml_add(ml.ml_sub(k, 2), lam2), k), k)
        while ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.norm(dx, ml.inf), ml.eps)) and ml.ml_bool(ml.ml_lt(counter, 20)))):
            P = 1
            P1 = 0
            counter = ml.ml_add(counter, 1)
            for k in ml.ml_iter(ml.ml_colon(1, n)):
                P2 = P1
                P1 = P
                P = ml.ml_sub(ml.ml_times(ml.ml_mtimes(ml.ml_get(r1, k), x), P1), ml.ml_mtimes(ml.ml_get(r2, k), P2))
            PP = ml.ml_rdivide(ml.ml_add(ml.ml_times(ml.ml_mtimes(ml.ml_neg(n), x), P), ml.ml_mtimes(ml.ml_sub(ml.ml_add(n, lam2), 1), P1)), ml.ml_sub(1, ml.ml_power(x, 2)))
            dx = ml.ml_rdivide(P, PP)
            x = ml.ml_sub(x, dx)
        P = 1
        P1 = 0
        for k in ml.ml_iter(ml.ml_colon(1, n)):
            P2 = P1
            P1 = P
            P = ml.ml_sub(ml.ml_times(ml.ml_mtimes(ml.ml_get(r1, k), x), P1), ml.ml_mtimes(ml.ml_get(r2, k), P2))
        c2 = ml.ml_sub(1, ml.ml_times(x, x))
        PP = ml.ml_rdivide(ml.ml_add(ml.ml_times(ml.ml_mtimes(ml.ml_neg(n), x), P), ml.ml_mtimes(ml.ml_sub(ml.ml_add(n, lam2), 1), P1)), c2)
        w = ml.ml_rdivide(1, ml.ml_times(c2, ml.ml_power(PP, 2)))
        if ml.ml_bool(ml.ml_ge(n, 20)):
            cte = gammaratio(ml.ml_add(n, 1), ml.ml_sub(lam2, 1))
            C = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mpower(4, ml.ml_sub(1, lambda_)), ml.pi), cte), ml.exp(ml.ml_mtimes(2, ml.gammaln(ml.ml_add(lambda_, 1)))))
        else:
            C = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mpower(4, ml.ml_sub(1, lambda_)), ml.pi), ml.exp(ml.ml_sub(ml.ml_sub(ml.gammaln(ml.ml_add(n, lam2)), ml.gammaln(ml.ml_add(n, 1))), ml.ml_mtimes(2, ml.gammaln(ml.ml_add(lambda_, 1))))))
        C = ml.ml_mtimes(ml.ml_mtimes(C, lambda_), lambda_)
        w = ml.ml_mtimes(C, w)
        s = ml.mod(n, 2)
        x = ml.ml_vertcat(ml.ml_neg(ml.ml_get(x, ml.ml_colon(1, ml.ml_sub(m, s)))), ml.ml_get(x, ml.ml_colon(m, 1, ml.ml_neg(1))))
        w = ml.ml_ctranspose(ml.ml_vertcat(ml.ml_get(w, ml.ml_colon(1, ml.ml_sub(m, s))), ml.ml_get(w, ml.ml_colon(m, 1, ml.ml_neg(1)))))
        ders = ml.ml_vertcat(ml.ml_get(PP, ml.ml_colon(1, ml.ml_sub(m, s))), ml.ml_get(PP, ml.ml_colon(m, 1, ml.ml_neg(1))))
        v = ml.ml_rdivide(1, ders)
        return ml.ml_return_n(_nargout, x, w, v)

def asy(n: Any = _UNSET, lambda_: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        t = ml.ml_empty()
        if ml.ml_bool(ml.ml_le(n, 21)):
            nbdy = ml.floor(ml.ml_mtimes(0.5, ml.ml_add(n, 1)))
            _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, asy1, n, lambda_, nbdy)
            x = _out_0
            w = _out_1
            v = _out_2
            t = _out_3
            return ml.ml_return_n(_nargout, x, w, v, t)
        nbdy = 10
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, asy1, n, lambda_, nbdy)
        x = _out_0
        w = _out_1
        v = _out_2
        t = _out_3
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, asy2, n, lambda_, nbdy)
        x2 = _out_0
        w2 = _out_1
        v2 = _out_2
        t2 = _out_3
        bdyidx1 = ml.ml_colon(ml.ml_sub(n, ml.ml_sub(nbdy, 1)), n)
        bdyidx2 = ml.ml_colon(nbdy, 1, ml.ml_neg(1))
        x = ml.ml_set_cow(x, x2, bdyidx1)
        w = ml.ml_set_cow(w, w2, bdyidx1)
        v = ml.ml_set_cow(v, v2, bdyidx1)
        t = ml.ml_set_cow(t, t2, bdyidx1)
        x = ml.ml_set_cow(x, ml.ml_neg(x2), bdyidx2)
        w = ml.ml_set_cow(w, w2, bdyidx2)
        v = ml.ml_set_cow(v, v2, bdyidx2)
        t = ml.ml_set_cow(t, ml.ml_sub(ml.pi, t2), bdyidx2)
        return ml.ml_return_n(_nargout, x, w, v, t)

def asy1(n: Any = _UNSET, lambda_: Any = _UNSET, nbdy: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        t = ml.ml_empty()
        def feval_asy1(n: Any = _UNSET, t: Any = _UNSET, flag: Any = _UNSET) -> Any:
            nonlocal k
            _nargout = ml.nargout()
            with ml.nargout_context(1):
                vals = ml.ml_empty()
                ders = ml.ml_empty()
                cosAlpha = ml.ml_empty()
                sinAlpha = ml.ml_empty()
                tmp = ml.ml_empty()
                r = ml.mod(lambda_, 2)
                if ml.ml_bool((ml.ml_bool(ml.ml_eq(r, 0)) or ml.ml_bool(ml.ml_eq(r, 1)))):
                    M = ml.ml_sub(lambda_, 1)
                else:
                    M = 30
                c = ml.cumprod(ml.ml_rdivide(ml.ml_colon(ml.ml_sub(1, lambda_), ml.ml_sub(M, lambda_)), ml.ml_colon(ml.ml_sub(ml.ml_add(n, lambda_), 1), ml.ml_sub(ml.ml_add(n, lambda_), M), ml.ml_neg(1))))
                d = ml.cumprod(ml.ml_rdivide(ml.ml_colon(ml.ml_add(1, lambda_), ml.ml_add(ml.ml_sub(M, 1), lambda_)), ml.ml_colon(2, M)))
                d = ml.ml_mtimes(lambda_, ml.ml_horzcat(1, d))
                c = ml.ml_horzcat(1, ml.ml_times(c, d))
                M = ml.ml_add(M, 1)
                onesT = ml.ones(1, ml.length(t))
                onesM = ml.ones(M, 1)
                Mlam = ml.ml_transpose(ml.ml_add(ml.ml_colon(0, ml.ml_sub(M, 1)), lambda_))
                Mnlam = ml.ml_transpose(ml.ml_sub(ml.ml_add(n, lambda_), ml.ml_colon(0, ml.ml_sub(M, 1))))
                onesMcotT = ml.ml_mtimes(onesM, ml.cot(t))
                MnlamonesT = ml.ml_mtimes(Mnlam, onesT)
                MlamonesT = ml.ml_mtimes(Mlam, onesT)
                twoSinT = ml.ml_mtimes(onesM, ml.ml_mtimes(2, ml.sin(t)))
                denom = ml.ml_rdivide(ml.cumprod(twoSinT), ml.ml_power(twoSinT, ml.ml_sub(1, lambda_)))
                if ml.ml_bool(ml.ml_not(flag)):
                    alpha = ml.ml_sub(ml.ml_times(MnlamonesT, ml.ml_mtimes(onesM, t)), ml.ml_mtimes(ml.ml_mtimes(0.5, ml.pi), MlamonesT))
                    cosAlpha = ml.cos(alpha)
                    sinAlpha = ml.sin(alpha)
                else:
                    k = ml.ml_colon(ml.numel(t), 1, ml.ml_neg(1))
                    ta = ml.double(ml.single(t))
                    tb = ml.ml_sub(t, ta)
                    hi = ml.ml_mtimes(n, ta)
                    lo = ml.ml_add(ml.ml_mtimes(n, tb), ml.ml_mtimes(lambda_, t))
                    pia = ml.double(ml.single(ml.pi))
                    pib = ml.ml_sub(ml.pi, pia)
                    dh = ml.ml_sub(ml.ml_sub(ml.ml_add(ml.ml_sub(hi, ml.ml_mtimes(ml.ml_sub(k, 0.25), pia)), lo), ml.ml_mtimes(ml.ml_mtimes(0.5, ml.ml_sub(lambda_, 0.5)), pia)), ml.ml_mtimes(ml.ml_add(ml.ml_sub(k, 0.25), ml.ml_mtimes(0.5, ml.ml_sub(lambda_, 0.5))), pib))
                    tmp = 0
                    sgn = 1
                    fact = 1
                    DH = dh
                    dh2 = ml.ml_times(dh, dh)
                    for jj in ml.ml_iter(ml.ml_colon(0, 100)):
                        dc = ml.ml_mrdivide(ml.ml_mtimes(sgn, DH), fact)
                        tmp = ml.ml_add(tmp, dc)
                        sgn = ml.ml_neg(sgn)
                        fact = ml.ml_mtimes(ml.ml_mtimes(fact, ml.ml_add(ml.ml_mtimes(2, jj), 3)), ml.ml_add(ml.ml_mtimes(2, jj), 2))
                        DH = ml.ml_times(DH, dh2)
                        if ml.ml_bool(ml.ml_lt(ml.norm(dc, ml.inf), ml.ml_mrdivide(ml.eps, 2000))):
                            break
                    tmp = ml.ml_set_cow(tmp, ml.ml_neg(ml.ml_get(tmp, ml.ml_colon(2, ml.ml_end(tmp, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(tmp, 0, 1), 2))
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(tmp))
                    loc = _out_1
                    tmp = ml.ml_mtimes(ml.sign(ml.ml_mtimes(ml.cos(ml.ml_sub(ml.ml_mtimes(ml.ml_add(n, lambda_), ml.ml_get(t, loc)), ml.ml_mtimes(ml.ml_mtimes(0.5, lambda_), ml.pi))), ml.ml_get(tmp, loc))), tmp)
                    cosAlpha = ml.ml_set_cow(cosAlpha, tmp, 1, ml.ML_COLON)
                    tmp = 0
                    sgn = 1
                    fact = 1
                    DH = 1
                    dh2 = ml.ml_times(dh, dh)
                    for jj in ml.ml_iter(ml.ml_colon(0, 100)):
                        dc = ml.ml_mrdivide(ml.ml_mtimes(sgn, DH), fact)
                        tmp = ml.ml_add(tmp, dc)
                        sgn = ml.ml_neg(sgn)
                        fact = ml.ml_mtimes(ml.ml_mtimes(fact, ml.ml_add(ml.ml_mtimes(2, jj), 2)), ml.ml_add(ml.ml_mtimes(2, jj), 1))
                        DH = ml.ml_times(DH, dh2)
                        if ml.ml_bool(ml.ml_lt(ml.norm(dc, ml.inf), ml.ml_mrdivide(ml.eps, 2000))):
                            break
                    tmp = ml.ml_set_cow(tmp, ml.ml_neg(ml.ml_get(tmp, ml.ml_colon(2, ml.ml_end(tmp, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(tmp, 0, 1), 2))
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(tmp))
                    loc = _out_1
                    tmp = ml.ml_mtimes(ml.sign(ml.ml_mtimes(ml.sin(ml.ml_sub(ml.ml_mtimes(ml.ml_add(n, lambda_), ml.ml_get(t, loc)), ml.ml_mtimes(ml.ml_mtimes(0.5, lambda_), ml.pi))), ml.ml_get(tmp, loc))), tmp)
                    sinAlpha = ml.ml_set_cow(sinAlpha, tmp, 1, ml.ML_COLON)
                    sint = ml.sin(t)
                    cost = ml.cos(t)
                    for kk in ml.ml_iter(ml.ml_colon(2, M)):
                        cosAlpha = ml.ml_set_cow(cosAlpha, ml.ml_sub(ml.ml_times(ml.ml_get(sinAlpha, ml.ml_sub(kk, 1), ml.ML_COLON), cost), ml.ml_times(ml.ml_get(cosAlpha, ml.ml_sub(kk, 1), ml.ML_COLON), sint)), kk, ml.ML_COLON)
                        sinAlpha = ml.ml_set_cow(sinAlpha, ml.ml_neg(ml.ml_add(ml.ml_times(ml.ml_get(cosAlpha, ml.ml_sub(kk, 1), ml.ML_COLON), cost), ml.ml_times(ml.ml_get(sinAlpha, ml.ml_sub(kk, 1), ml.ML_COLON), sint))), kk, ml.ML_COLON)
                vals = ml.ml_mtimes(c, ml.ml_rdivide(cosAlpha, denom))
                numer = ml.ml_add(ml.ml_times(MnlamonesT, sinAlpha), ml.ml_times(ml.ml_times(MlamonesT, cosAlpha), onesMcotT))
                ders = ml.ml_mtimes(ml.ml_neg(c), ml.ml_rdivide(numer, denom))
                return ml.ml_return_n(_nargout, vals, ders)

        k = ml.ml_colon(ml.floor(ml.ml_mrdivide(ml.ml_add(n, 1), 2)), 1, ml.ml_neg(1))
        t0 = ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(k, ml.ml_mtimes(ml.ml_sub(1, lambda_), 0.5)), ml.ml_add(n, lambda_)), ml.pi)
        cos2 = ml.ml_power(ml.cos(t0), 2)
        t = ml.ml_add(t0, ml.ml_times(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(lambda_, ml.ml_sub(1, lambda_)), ml.ml_mtimes(2, ml.ml_mpower(ml.ml_add(n, lambda_), 2))), ml.ml_sub(1, ml.ml_rdivide(ml.ml_add(6, ml.ml_mtimes(ml.ml_mtimes(lambda_, ml.ml_sub(1, lambda_)), ml.ml_sub(9, ml.ml_mtimes(2, cos2)))), ml.ml_mtimes(ml.ml_mtimes(12, ml.ml_mpower(ml.ml_add(n, lambda_), 2)), ml.ml_sub(1, cos2))))), ml.cot(t0)))
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(lambda_, 0)) and ml.ml_bool(ml.ml_lt(lambda_, 1)))):
            if ml.ml_bool(ml.ml_lt(t, t0)):
                t = t0
        mint = ml.ml_get(t, ml.ml_add(ml.ml_sub(ml.ml_end(t, 0, 1), nbdy), 1))
        idx = ml.max(ml.ml_sub(ml.find(ml.ml_lt(t, mint), 1), 1), 1)
        dt = ml.inf
        while ml.ml_bool(ml.ml_gt(ml.norm(dt, ml.inf), ml.ml_mrdivide(ml.sqrt(ml.eps), 1000))):
            _out_0, _out_1 = ml.ml_call_nargout(2, feval_asy1, n, t, 0)
            vals = _out_0
            ders = _out_1
            dt = ml.ml_rdivide(vals, ders)
            t = ml.ml_sub(t, dt)
            dt = ml.ml_get(dt, ml.ml_colon(1, ml.ml_sub(idx, 1)))
        _out_0, _out_1 = ml.ml_call_nargout(2, feval_asy1, n, t, 0)
        vals = _out_0
        ders = _out_1
        t = ml.ml_transpose(ml.ml_sub(t, ml.ml_rdivide(vals, ders)))
        ratio1 = gammaratio(ml.ml_add(n, lambda_), lambda_)
        ratio2 = gammaratio(ml.ml_add(n, lambda_), ml.ml_sub(1, lambda_))
        cte = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mpower(4, ml.ml_neg(lambda_)), ml.pi), ratio1), ratio2)
        x = ml.cos(t)
        w = ml.ml_rdivide(cte, ml.ml_power(ders, 2))
        v = ml.ml_transpose(ml.ml_rdivide(ml.ml_transpose(ml.sin(t)), ders))
        if ml.ml_bool(ml.mod(n, 2)):
            x = ml.ml_set_cow(x, 0, 1)
            t = ml.ml_set_cow(t, ml.ml_mrdivide(ml.pi, 2), 1)
            x = ml.ml_vertcat(ml.ml_neg(ml.ml_get(x, ml.ml_colon(ml.ml_end(x, 0, 1), 2, ml.ml_neg(1)))), x)
            w = ml.ml_horzcat(ml.ml_get(w, ml.ml_colon(ml.ml_end(w, 0, 1), 2, ml.ml_neg(1))), w)
            v = ml.ml_neg(ml.ml_vertcat(ml.ml_get(v, ml.ml_colon(ml.ml_end(v, 0, 1), 2, ml.ml_neg(1))), v))
            t = ml.ml_vertcat(ml.ml_sub(ml.pi, ml.ml_get(t, ml.ml_colon(ml.ml_end(t, 0, 1), 2, ml.ml_neg(1)))), t)
        else:
            x = ml.ml_vertcat(ml.ml_neg(ml.ml_get(x, ml.ml_colon(ml.ml_end(x, 0, 1), 1, ml.ml_neg(1)))), x)
            w = ml.ml_horzcat(ml.ml_get(w, ml.ml_colon(ml.ml_end(w, 0, 1), 1, ml.ml_neg(1))), w)
            v = ml.ml_vertcat(ml.ml_neg(ml.ml_get(v, ml.ml_colon(ml.ml_end(v, 0, 1), 1, ml.ml_neg(1)))), v)
            t = ml.ml_vertcat(ml.ml_sub(ml.pi, ml.ml_get(t, ml.ml_colon(ml.ml_end(t, 0, 1), 1, ml.ml_neg(1)))), t)
        return ml.ml_return_n(_nargout, x, w, v, t)

def asy2(n: Any = _UNSET, lambda_: Any = _UNSET, nbdy: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        t = ml.ml_empty()
        def feval_asy2(n: Any = _UNSET, t: Any = _UNSET, flag: Any = _UNSET) -> Any:
            nonlocal Ak, k, w
            _nargout = ml.nargout()
            with ml.nargout_context(1):
                vals = ml.ml_empty()
                ders = ml.ml_empty()
                Akp_t = ml.ml_empty()
                Bk = ml.ml_empty()
                rho = ml.ml_add(n, lambda_)
                rho2 = ml.ml_sub(rho, 1)
                A = Lam
                Ja = ml.besselj(a, ml.ml_mtimes(rho, t), 0)
                Jb = ml.besselj(ml.ml_add(a, 1), ml.ml_mtimes(rho, t), 0)
                Jbb = ml.besselj(ml.ml_add(a, 1), ml.ml_mtimes(rho2, t), 0)
                if ml.ml_bool(ml.ml_not(flag)):
                    Jab = ml.besselj(a, ml.ml_mtimes(rho2, t), 0)
                else:
                    Jab = besselTaylor(ml.ml_neg(t), ml.ml_mtimes(rho, t), a)
                gt = ml.ml_mtimes(ml.ml_mtimes(2, A), ml.ml_sub(ml.cot(t), ml.ml_rdivide(1, t)))
                gtdx = ml.ml_mtimes(ml.ml_mtimes(0.5, A), ml.ml_sub(ml.ml_sub(ml.ml_rdivide(4, ml.ml_power(t, 2)), ml.ml_power(ml.csc(ml.ml_mrdivide(t, 2)), 2)), ml.ml_power(ml.sec(ml.ml_mrdivide(t, 2)), 2)))
                tB0 = ml.ml_mtimes(0.25, gt)
                A10 = ml.ml_mrdivide(ml.ml_mtimes(a, A), 6)
                A1 = ml.ml_sub(ml.ml_sub(ml.ml_sub(ml.ml_mrdivide(gtdx, 8), ml.ml_rdivide(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_add(1, ml.ml_mtimes(2, a)), 8), gt), t)), ml.ml_mrdivide(ml.ml_power(gt, 2), 32)), A10)
                tB1t = ml.ml_get(tB1, t)
                A2t = ml.ml_get(A2, t)
                vals = ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(Ja, ml.ml_mrdivide(ml.ml_times(Jb, tB0), rho)), ml.ml_mrdivide(ml.ml_times(Ja, A1), ml.ml_mpower(rho, 2))), ml.ml_mrdivide(ml.ml_times(Jb, tB1t), ml.ml_mpower(rho, 3))), ml.ml_mrdivide(ml.ml_times(Ja, A2t), ml.ml_mpower(rho, 4)))
                ders = ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(Jab, ml.ml_mrdivide(ml.ml_times(Jbb, tB0), rho2)), ml.ml_mrdivide(ml.ml_times(Jab, A1), ml.ml_mpower(rho2, 2))), ml.ml_mrdivide(ml.ml_times(Jbb, tB1t), ml.ml_mpower(rho2, 3))), ml.ml_mrdivide(ml.ml_times(Jab, A2t), ml.ml_mpower(rho2, 4)))
                tB2t = ml.ml_get(tB2, t)
                A3t = ml.ml_get(A3, t)
                dv = ml.ml_add(ml.ml_mrdivide(ml.ml_times(Jb, tB2t), ml.ml_mpower(rho, 5)), ml.ml_mrdivide(ml.ml_times(Ja, A3t), ml.ml_mpower(rho, 6)))
                vals = ml.ml_add(vals, dv)
                dd = ml.ml_add(ml.ml_mrdivide(ml.ml_times(Jbb, tB2t), ml.ml_mpower(rho2, 5)), ml.ml_mrdivide(ml.ml_times(Jab, A3t), ml.ml_mpower(rho2, 6)))
                ders = ml.ml_add(ders, dd)
                valstmp = vals
                denom = ml.ml_power(ml.ml_mrdivide(ml.sin(t), 2), lambda_)
                vals = ml.ml_times(ml.ml_rdivide(ml.sqrt(t), denom), valstmp)
                C2 = ml.ml_mtimes(ml.ml_mrdivide(n, ml.ml_add(n, a)), ml.ml_mpower(ml.ml_mrdivide(rho, rho2), a))
                ders = ml.ml_mrdivide(ml.ml_add(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(n), ml.ml_sub(ml.ml_mtimes(2, ml.ml_add(n, lambda_)), 1)), ml.cos(t)), valstmp), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.ml_mpower(ml.ml_add(n, a), 2)), C2), ders)), ml.ml_sub(ml.ml_mtimes(2, ml.ml_add(n, lambda_)), 1))
                ders = ml.ml_times(ders, ml.ml_rdivide(ml.sqrt(t), ml.ml_times(denom, ml.sin(t))))
                if ml.ml_bool((ml.ml_bool(ml.ml_gt(lambda_, 1)) or ml.ml_bool(ml.ml_lt(lambda_, 0)))):
                    del_ = ml.inf
                    deld = del_
                    k = 3
                    alph = ml.ml_sub(lambda_, 0.5)
                    while ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_gt(del_, ml.eps)) and ml.ml_bool(ml.ml_gt(deld, ml.eps)))) and ml.ml_bool(ml.ml_le(k, 60)))):
                        Akp = ml.ml_mtimes(Dint, Ak)
                        Akp = ml.ml_sub(Akp, ml.ml_get(Akp, 1))
                        Akp_t = ml.ml_rdivide(Akp, t)
                        w = ml.ml_sub(ml.ml_mrdivide(ml.pi, 2), ml.ml_get(t, ml.ml_colon(2, ml.ml_end(t, 0, 1))))
                        w = ml.ml_set_cow(w, ml.ml_neg(ml.ml_get(w, ml.ml_colon(2, ml.ml_end(w, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(w, 0, 1), 2))
                        w = ml.ml_set_cow(w, ml.ml_mtimes(0.5, ml.ml_get(w, ml.ml_end(w, 0, 1))), ml.ml_end(w, 0, 1))
                        Akp_t = ml.ml_set_cow(Akp_t, ml.ml_mrdivide(ml.sum(ml.ml_times(w, ml.ml_get(Akp_t, ml.ml_colon(2, ml.ml_end(Akp_t, 0, 1))))), ml.sum(w)), 1)
                        tBk = ml.ml_add(ml.ml_sub(ml.ml_mtimes(ml.ml_neg(0.5), Akp), ml.ml_mtimes(ml.ml_add(0.5, alph), ml.ml_mtimes(Cint, Akp_t))), ml.ml_mtimes(ml.ml_mtimes(0.5, Cint), ml.ml_times(f2, Ak)))
                        Bk = ml.ml_rdivide(tBk, t)
                        Bk = ml.ml_set_cow(Bk, ml.ml_mrdivide(ml.sum(ml.ml_times(w, ml.ml_get(Bk, ml.ml_colon(2, ml.ml_end(Bk, 0, 1))))), ml.sum(w)), 1)
                        K = ml.ml_mtimes(Cint, ml.ml_times(f2, tBk))
                        Ak1 = ml.ml_sub(ml.ml_sub(ml.ml_mtimes(0.5, ml.ml_mtimes(Dint, tBk)), ml.ml_mtimes(ml.ml_add(0.5, alph), Bk)), ml.ml_mtimes(0.5, K))
                        Ak1 = ml.ml_sub(Ak1, ml.ml_get(Ak1, 1))
                        Atemp = Ak1
                        tBk = (lambda t=t, tBk=tBk, v=v: (lambda theta: bary(theta, tBk, t, v)))()
                        Ak1 = (lambda Ak1=Ak1, t=t, v=v: (lambda theta: bary(theta, Ak1, t, v)))()
                        tBkt = ml.ml_get(tBk, t)
                        Ak1t = ml.ml_get(Ak1, t)
                        dv = ml.ml_add(ml.ml_mrdivide(ml.ml_times(Jb, tBkt), ml.ml_mpower(rho, ml.ml_add(ml.ml_mtimes(2, k), 1))), ml.ml_mrdivide(ml.ml_times(Ja, Ak1t), ml.ml_mpower(rho, ml.ml_add(ml.ml_mtimes(2, k), 2))))
                        dd = ml.ml_add(ml.ml_mrdivide(ml.ml_times(Jbb, tBkt), ml.ml_mpower(rho2, ml.ml_add(ml.ml_mtimes(2, k), 1))), ml.ml_mrdivide(ml.ml_times(Jab, Ak1t), ml.ml_mpower(rho2, ml.ml_add(ml.ml_mtimes(2, k), 2))))
                        del_ = ml.ml_rdivide(ml.ml_times(ml.sqrt(t), dv), denom)
                        vals = ml.ml_add(vals, del_)
                        deld = ml.ml_times(ml.ml_mrdivide(ml.ml_add(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(n), ml.ml_sub(ml.ml_mtimes(2, ml.ml_add(n, lambda_)), 1)), ml.cos(t)), dv), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.ml_mpower(ml.ml_add(n, a), 2)), C2), dd)), ml.ml_sub(ml.ml_mtimes(2, ml.ml_add(n, lambda_)), 1)), ml.ml_rdivide(ml.sqrt(t), ml.ml_times(denom, ml.sin(t))))
                        ders = ml.ml_add(ders, deld)
                        k = ml.ml_add(k, 1)
                        Ak = Atemp
                        del_ = ml.norm(ml.ml_rdivide(del_, vals), ml.inf)
                        deld = ml.norm(ml.ml_rdivide(deld, ders), ml.inf)
                return ml.ml_return_n(_nargout, vals, ders)

        k = ml.ml_transpose(ml.ml_colon(1, nbdy))
        Lam = ml.ml_mtimes(lambda_, ml.ml_sub(1, lambda_))
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(lambda_, 1)) or ml.ml_bool(ml.ml_lt(lambda_, 0)))):
            N = ml.sqrt(ml.ml_add(ml.ml_mpower(ml.ml_add(n, lambda_), 2), ml.ml_mrdivide(ml.ml_mtimes(lambda_, ml.ml_sub(1, lambda_)), 3)))
            bz = besselroots(ml.ml_sub(lambda_, 0.5), nbdy)
            t = ml.ml_sub(ml.ml_mrdivide(bz, N), ml.ml_mrdivide(ml.ml_times(ml.ml_mrdivide(Lam, 90), ml.ml_add(ml.ml_power(bz, 3), ml.ml_times(ml.ml_mtimes(2, ml.ml_sub(ml.ml_sub(ml.ml_mpower(lambda_, 2), lambda_), 0.75)), bz))), ml.ml_mpower(N, 5)))
        else:
            t0 = ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(k, ml.ml_mtimes(ml.ml_sub(1, lambda_), 0.5)), ml.ml_add(n, lambda_)), ml.pi)
            cos2 = ml.ml_power(ml.cos(t0), 2)
            t = ml.ml_add(t0, ml.ml_times(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(lambda_, ml.ml_sub(1, lambda_)), ml.ml_mtimes(2, ml.ml_mpower(ml.ml_add(n, lambda_), 2))), ml.ml_sub(1, ml.ml_rdivide(ml.ml_add(6, ml.ml_mtimes(ml.ml_mtimes(lambda_, ml.ml_sub(1, lambda_)), ml.ml_sub(9, ml.ml_mtimes(2, cos2)))), ml.ml_mtimes(ml.ml_mtimes(12, ml.ml_mpower(ml.ml_add(n, lambda_), 2)), ml.ml_sub(1, cos2))))), ml.cot(t0)))
            if ml.ml_bool(ml.ml_lt(t, t0)):
                t = t0
        a = ml.ml_sub(lambda_, 0.5)
        b = a
        dt = ml.inf
        j = 0
        cut = ml.ml_colon(1, 10)
        while ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.norm(dt, ml.inf), ml.ml_mrdivide(ml.sqrt(ml.eps), 1000))) and ml.ml_bool(ml.ml_lt(j, 20)))):
            _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6, _out_7, _out_8 = ml.ml_call_nargout(9, asy2_firstterms, a, b, t, n)
            tB1 = _out_0
            A2 = _out_1
            tB2 = _out_2
            A3 = _out_3
            Ak = _out_4
            Cint = _out_5
            Dint = _out_6
            f2 = _out_7
            v = _out_8
            Ak = ml.ml_get(Ak, cut)
            Cint = ml.ml_get(Cint, cut, cut)
            Dint = ml.ml_get(Dint, cut, cut)
            f2 = ml.ml_get(f2, cut)
            v = ml.ml_get(v, cut)
            _out_0, _out_1 = ml.ml_call_nargout(2, feval_asy2, n, t, 0)
            vals = _out_0
            ders = _out_1
            dt = ml.ml_rdivide(vals, ders)
            t = ml.ml_add(t, dt)
            j = ml.ml_add(j, 1)
        _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6, _out_7, _out_8 = ml.ml_call_nargout(9, asy2_firstterms, a, b, t, n)
        tB1 = _out_0
        A2 = _out_1
        tB2 = _out_2
        A3 = _out_3
        Ak = _out_4
        Cint = _out_5
        Dint = _out_6
        f2 = _out_7
        v = _out_8
        Ak = ml.ml_get(Ak, cut)
        Cint = ml.ml_get(Cint, cut, cut)
        Dint = ml.ml_get(Dint, cut, cut)
        f2 = ml.ml_get(f2, cut)
        v = ml.ml_get(v, cut)
        _out_0, _out_1 = ml.ml_call_nargout(2, feval_asy2, n, t, 1)
        vals = _out_0
        ders = _out_1
        dt = ml.ml_rdivide(vals, ders)
        t = ml.ml_add(t, dt)
        t = ml.ml_get(t, ml.ml_colon(nbdy, 1, ml.ml_neg(1)))
        ders = ml.ml_get(ders, ml.ml_colon(nbdy, 1, ml.ml_neg(1)))
        ratio = gammaratio(ml.ml_add(n, ml.ml_mtimes(2, lambda_)), ml.ml_sub(1, ml.ml_mtimes(2, lambda_)))
        cte = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mpower(2, ml.ml_add(ml.ml_mtimes(2, lambda_), 1)), ml.ml_mpower(ml.ml_add(n, lambda_), ml.ml_sub(ml.ml_mtimes(2, lambda_), 1))), ratio)
        x = ml.cos(t)
        w = ml.ml_transpose(ml.ml_rdivide(cte, ml.ml_power(ders, 2)))
        if ml.ml_bool(ml.find(ml.ml_eq(w, 0))):
            ml.warning('CHEBFUN:ultrapts:largeNLAMDBA', 'Some WEIGHTS near the boundary region become zero due to overflow.')
        ratio = gammaratio(ml.ml_add(n, ml.ml_mtimes(2, lambda_)), ml.ml_neg(lambda_))
        C1 = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mpower(2, ml.ml_add(ml.ml_mtimes(2, lambda_), 0.5)), ml.sqrt(ml.pi)), ml.ml_mpower(ml.ml_add(n, lambda_), ml.ml_sub(lambda_, 0.5))), ratio)
        v = ml.ml_rdivide(ml.sin(t), ml.ml_mrdivide(ders, C1))
        return ml.ml_return_n(_nargout, x, w, v, t)

def besselTaylor(t: Any = _UNSET, z: Any = _UNSET, a: Any = _UNSET) -> Any:
    Ja = ml.ml_empty()
    AA = ml.ml_empty()
    nck = ml.ml_empty()
    npts = ml.numel(t)
    kmax = 30
    H = ml.ml_transpose(ml.bsxfun(ml.ml_power, t, ml.ml_colon(0, kmax)))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.ml_colon(ml.ml_neg(kmax), kmax), z)
    nu = _out_0
    JK = _out_1
    Bjk = ml.besselj(ml.ml_add(a, nu), JK, 0)
    nck = ml.abs(ml.pascal(ml.floor(ml.ml_mtimes(1.25, kmax)), 1))
    nck = ml.ml_set_cow(nck, ml.ml_empty(), 1, ml.ML_COLON)
    AA = ml.ml_horzcat(ml.ml_get(Bjk, ml.ML_COLON, ml.ml_add(kmax, 1)), ml.zeros(npts, kmax))
    fact = 1
    for k in ml.ml_iter(ml.ml_colon(1, kmax)):
        sgn = 1
        for l in ml.ml_iter(ml.ml_colon(0, k)):
            AA = ml.ml_set_cow(AA, ml.ml_add(ml.ml_get(AA, ml.ML_COLON, ml.ml_add(k, 1)), ml.ml_mtimes(ml.ml_mtimes(sgn, ml.ml_get(nck, k, ml.ml_add(l, 1))), ml.ml_get(Bjk, ml.ML_COLON, ml.ml_add(ml.ml_sub(ml.ml_add(kmax, ml.ml_mtimes(2, l)), k), 1)))), ml.ML_COLON, ml.ml_add(k, 1))
            sgn = ml.ml_neg(sgn)
        fact = ml.ml_mtimes(k, fact)
        AA = ml.ml_set_cow(AA, ml.ml_mrdivide(ml.ml_mrdivide(ml.ml_get(AA, ml.ML_COLON, ml.ml_add(k, 1)), ml.ml_mpower(2, k)), fact), ml.ML_COLON, ml.ml_add(k, 1))
    Ja = ml.zeros(npts, 1)
    for k in ml.ml_iter(ml.ml_colon(1, npts)):
        Ja = ml.ml_set_cow(Ja, ml.ml_mtimes(ml.ml_get(AA, k, ml.ML_COLON), ml.ml_get(H, ml.ML_COLON, k)), k, 1)
    return Ja

def asy2_firstterms(alph: Any = _UNSET, bet: Any = _UNSET, theta: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        tB1 = ml.ml_empty()
        A2 = ml.ml_empty()
        tB2 = ml.ml_empty()
        A3 = ml.ml_empty()
        Ak = ml.ml_empty()
        C = ml.ml_empty()
        D = ml.ml_empty()
        f = ml.ml_empty()
        v = ml.ml_empty()
        A1p_t = ml.ml_empty()
        A2p_t = ml.ml_empty()
        B0 = ml.ml_empty()
        B0p = ml.ml_empty()
        B1 = ml.ml_empty()
        B2 = ml.ml_empty()
        g = ml.ml_empty()
        gp = ml.ml_empty()
        gpp = ml.ml_empty()
        w = ml.ml_empty()
        A = ml.ml_sub(0.25, ml.ml_mpower(alph, 2))
        B = ml.ml_sub(0.25, ml.ml_mpower(bet, 2))
        c = ml.max(ml.max(theta), 0.5)
        if ml.ml_bool(ml.ml_lt(n, 30)):
            N = ml.ceil(ml.ml_sub(40, n))
        elif ml.ml_bool((ml.ml_bool(ml.ml_ge(n, 30)) and ml.ml_bool(ml.ml_gt(c, ml.ml_sub(ml.ml_mrdivide(ml.pi, 2), 0.5))))):
            N = 15
        else:
            N = 10
        Nm1 = ml.ml_sub(N, 1)
        t = ml.ml_mtimes(ml.ml_mtimes(0.5, c), ml.ml_add(ml.ml_transpose(ml.sin(ml.ml_mrdivide(ml.ml_mtimes(ml.pi, ml.ml_colon(ml.ml_neg(Nm1), Nm1, 2)), ml.ml_mtimes(2, Nm1)))), 1))
        v = ml.ml_vertcat(0.5, ml.ones(Nm1, 1))
        v = ml.ml_set_cow(v, ml.ml_neg(1), ml.ml_colon(2, ml.ml_end(v, 0, 1), 2))
        v = ml.ml_set_cow(v, ml.ml_mtimes(0.5, ml.ml_get(v, ml.ml_end(v, 0, 1))), ml.ml_end(v, 0, 1))
        g = ml.ml_sub(ml.ml_mtimes(A, ml.ml_sub(ml.cot(ml.ml_mrdivide(t, 2)), ml.ml_rdivide(2, t))), ml.ml_mtimes(B, ml.tan(ml.ml_mrdivide(t, 2))))
        gp = ml.ml_sub(ml.ml_mtimes(A, ml.ml_sub(ml.ml_rdivide(2, ml.ml_power(t, 2)), ml.ml_mtimes(0.5, ml.ml_power(ml.csc(ml.ml_mrdivide(t, 2)), 2)))), ml.ml_mtimes(ml.ml_mtimes(0.5, ml.ml_sub(0.25, ml.ml_mpower(bet, 2))), ml.ml_power(ml.sec(ml.ml_mrdivide(t, 2)), 2)))
        gpp = ml.ml_sub(ml.ml_mtimes(A, ml.ml_add(ml.ml_rdivide(ml.ml_neg(4), ml.ml_power(t, 3)), ml.ml_times(ml.ml_mtimes(0.25, ml.sin(t)), ml.ml_power(ml.csc(ml.ml_mrdivide(t, 2)), 4)))), ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(4, B), ml.ml_power(ml.sin(ml.ml_mrdivide(t, 2)), 4)), ml.ml_power(ml.csc(t), 3)))
        g = ml.ml_set_cow(g, 0, 1)
        gp = ml.ml_set_cow(gp, ml.ml_sub(ml.ml_mrdivide(ml.ml_neg(A), 6), ml.ml_mtimes(0.5, B)), 1)
        gpp = ml.ml_set_cow(gpp, 0, 1)
        B0 = ml.ml_rdivide(ml.ml_mtimes(0.25, g), t)
        B0p = ml.ml_mtimes(0.25, ml.ml_sub(ml.ml_rdivide(gp, t), ml.ml_rdivide(g, ml.ml_power(t, 2))))
        B0 = ml.ml_set_cow(B0, ml.ml_mtimes(0.25, ml.ml_sub(ml.ml_mrdivide(ml.ml_neg(A), 6), ml.ml_mtimes(0.5, B))), 1)
        B0p = ml.ml_set_cow(B0p, 0, 1)
        A10 = ml.ml_mrdivide(ml.ml_mtimes(alph, ml.ml_add(A, ml.ml_mtimes(3, B))), 24)
        A1 = ml.ml_sub(ml.ml_sub(ml.ml_sub(ml.ml_mtimes(0.125, gp), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_add(1, ml.ml_mtimes(2, alph)), 2), B0)), ml.ml_mrdivide(ml.ml_power(g, 2), 32)), A10)
        A1p = ml.ml_sub(ml.ml_sub(ml.ml_mtimes(0.125, gpp), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_add(1, ml.ml_mtimes(2, alph)), 2), B0p)), ml.ml_mrdivide(ml.ml_times(gp, g), 16))
        A1p_t = ml.ml_rdivide(A1p, t)
        A1p_t = ml.ml_set_cow(A1p_t, ml.ml_add(ml.ml_sub(ml.ml_sub(ml.ml_sub(ml.ml_sub(ml.ml_mrdivide(ml.ml_neg(A), 720), ml.ml_mrdivide(ml.ml_mpower(A, 2), 576)), ml.ml_mrdivide(ml.ml_mtimes(A, B), 96)), ml.ml_mrdivide(ml.ml_mpower(B, 2), 64)), ml.ml_mrdivide(B, 48)), ml.ml_mtimes(alph, ml.ml_add(ml.ml_mrdivide(A, 720), ml.ml_mrdivide(B, 48)))), 1)
        fcos = ml.ml_rdivide(B, ml.ml_power(ml.ml_mtimes(2, ml.cos(ml.ml_mrdivide(t, 2))), 2))
        f = ml.ml_mtimes(ml.ml_neg(A), ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_mrdivide(1, 12), ml.ml_mrdivide(ml.ml_power(t, 2), 240)), ml.ml_mrdivide(ml.ml_power(t, 4), 6048)), ml.ml_mrdivide(ml.ml_power(t, 6), 172800)), ml.ml_mrdivide(ml.ml_power(t, 8), 5322240)), ml.ml_mrdivide(ml.ml_mtimes(691, ml.ml_power(t, 10)), 118879488000)), ml.ml_mrdivide(ml.ml_power(t, 12), 5748019200)), ml.ml_mrdivide(ml.ml_mtimes(3617, ml.ml_power(t, 14)), 711374856192000)), ml.ml_mrdivide(ml.ml_mtimes(43867, ml.ml_power(t, 16)), 300534953951232000)))
        idx = ml.ml_gt(t, 0.5)
        ti = ml.ml_get(t, idx)
        f = ml.ml_set_cow(f, ml.ml_times(A, ml.ml_sub(ml.ml_rdivide(1, ml.ml_power(ti, 2)), ml.ml_rdivide(1, ml.ml_power(ml.ml_mtimes(2, ml.sin(ml.ml_mrdivide(ti, 2))), 2)))), idx)
        f = ml.ml_sub(f, fcos)
        C = ml.ml_mtimes(chebcolloc2.cumsummat(N), ml.ml_mtimes(0.5, c))
        D = ml.ml_mtimes(chebcolloc2.diffmat(N), ml.ml_mrdivide(2, c))
        I = ml.ml_mtimes(C, A1p_t)
        J = ml.ml_mtimes(C, ml.ml_times(f, A1))
        tB1 = ml.ml_add(ml.ml_sub(ml.ml_mtimes(ml.ml_neg(0.5), A1p), ml.ml_mtimes(ml.ml_add(0.5, alph), I)), ml.ml_mtimes(0.5, J))
        tB1 = ml.ml_set_cow(tB1, 0, 1)
        B1 = ml.ml_rdivide(tB1, t)
        B1 = ml.ml_set_cow(B1, ml.ml_sub(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_mrdivide(A, 720), ml.ml_mrdivide(ml.ml_mpower(A, 2), 576)), ml.ml_mrdivide(ml.ml_mtimes(A, B), 96)), ml.ml_mrdivide(ml.ml_mpower(B, 2), 64)), ml.ml_mrdivide(B, 48)), ml.ml_mtimes(alph, ml.ml_add(ml.ml_add(ml.ml_mrdivide(ml.ml_mpower(A, 2), 576), ml.ml_mrdivide(ml.ml_mpower(B, 2), 64)), ml.ml_mrdivide(ml.ml_mtimes(A, B), 96)))), ml.ml_mtimes(ml.ml_mpower(alph, 2), ml.ml_add(ml.ml_mrdivide(A, 720), ml.ml_mrdivide(B, 48)))), 1)
        K = ml.ml_mtimes(C, ml.ml_times(f, tB1))
        A2 = ml.ml_sub(ml.ml_sub(ml.ml_mtimes(0.5, ml.ml_mtimes(D, tB1)), ml.ml_mtimes(ml.ml_add(0.5, alph), B1)), ml.ml_mtimes(0.5, K))
        A2 = ml.ml_sub(A2, ml.ml_get(A2, 1))
        A2p = ml.ml_mtimes(D, A2)
        A2p = ml.ml_sub(A2p, ml.ml_get(A2p, 1))
        A2p_t = ml.ml_rdivide(A2p, t)
        w = ml.ml_sub(ml.ml_mrdivide(ml.pi, 2), ml.ml_get(t, ml.ml_colon(2, ml.ml_end(t, 0, 1))))
        w = ml.ml_set_cow(w, ml.ml_neg(ml.ml_get(w, ml.ml_colon(2, ml.ml_end(w, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(w, 0, 1), 2))
        w = ml.ml_set_cow(w, ml.ml_mtimes(0.5, ml.ml_get(w, ml.ml_end(w, 0, 1))), ml.ml_end(w, 0, 1))
        A2p_t = ml.ml_set_cow(A2p_t, ml.ml_mrdivide(ml.sum(ml.ml_times(w, ml.ml_get(A2p_t, ml.ml_colon(2, ml.ml_end(A2p_t, 0, 1))))), ml.sum(w)), 1)
        tB2 = ml.ml_add(ml.ml_sub(ml.ml_mtimes(ml.ml_neg(0.5), A2p), ml.ml_mtimes(ml.ml_add(0.5, alph), ml.ml_mtimes(C, A2p_t))), ml.ml_mtimes(ml.ml_mtimes(0.5, C), ml.ml_times(f, A2)))
        B2 = ml.ml_rdivide(tB2, t)
        B2 = ml.ml_set_cow(B2, ml.ml_mrdivide(ml.sum(ml.ml_times(w, ml.ml_get(B2, ml.ml_colon(2, ml.ml_end(B2, 0, 1))))), ml.sum(w)), 1)
        K = ml.ml_mtimes(C, ml.ml_times(f, tB2))
        A3 = ml.ml_sub(ml.ml_sub(ml.ml_mtimes(0.5, ml.ml_mtimes(D, tB2)), ml.ml_mtimes(ml.ml_add(0.5, alph), B2)), ml.ml_mtimes(0.5, K))
        A3 = ml.ml_sub(A3, ml.ml_get(A3, 1))
        Ak = A3
        tB1 = (lambda t=t, tB1=tB1, v=v: (lambda theta: bary(theta, tB1, t, v)))()
        A2 = (lambda A2=A2, t=t, v=v: (lambda theta: bary(theta, A2, t, v)))()
        tB2 = (lambda t=t, tB2=tB2, v=v: (lambda theta: bary(theta, tB2, t, v)))()
        A3 = (lambda A3=A3, t=t, v=v: (lambda theta: bary(theta, A3, t, v)))()
        return ml.ml_return_n(_nargout, tB1, A2, tB2, A3, Ak, C, D, f, v)
