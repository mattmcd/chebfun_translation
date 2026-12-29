"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/jacpts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bary = LazySymbol('chebfun_target.translated.bary', 'bary')
besselroots = LazySymbol('chebfun_target.translated.besselroots', 'besselroots')
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
legpts = LazySymbol('chebfun_target.translated.legpts', 'legpts')
ultrapts = LazySymbol('chebfun_target.translated.ultrapts', 'ultrapts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def jacpts(n: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET, int: Any = _UNSET, meth: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (n, a, b, int, meth) if _a is not _UNSET])
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        interval = ml.ml_horzcat(ml.ml_neg(1), 1)
        method = 'default'
        method_set = 0
        if ml.ml_bool((ml.ml_bool(ml.ml_le(a, ml.ml_neg(1))) or ml.ml_bool(ml.ml_le(b, ml.ml_neg(1))))):
            ml.error('CHEBFUN:jacpts:sizeAB', 'Alpha and beta must be greater than -1.')
        elif ml.ml_bool((ml.ml_bool(ml.ml_ne(a, b)) and ml.ml_bool(ml.ml_gt(ml.max(a, b), 5)))):
            ml.warning('CHEBFUN:jacpts:largeAB', 'ALPHA~=BETA and MAX(ALPHA, BETA) > 5. Results may not be accurate.')
        if ml.ml_bool(ml.ml_gt(_nargin, 3)):
            if ml.ml_bool(ml.ml_eq(_nargin, 5)):
                interval = int
                method = meth
                method_set = 1
            elif ml.ml_bool(ml.ml_eq(_nargin, 4)):
                if ml.ml_bool(ml.ischar(int)):
                    method = int
                    method_set = ml.true
                else:
                    interval = int
            validStrings = ml.ml_cell(('default', 'GW', 'ASY', 'REC'))
            if ml.ml_bool(ml.ml_not(ml.any(ml.strcmpi(method, validStrings)))):
                if ml.ml_bool(ml.strcmpi(method, 'GLR')):
                    ml.error('CHEBFUN:jacpts:glr', 'The GLR algorithm is no longer supported.')
                ml.error('CHEBFUN:jacpts:inputs', ml.ml_horzcat('Unrecognised input string: ', method))
        if ml.ml_bool(ml.any(ml.isinf(interval))):
            ml.error('CHEBFUN:jacpts:infinterval', 'JACPTS() does not yet support infinite intervals')
        elif ml.ml_bool(ml.ml_gt(ml.numel(interval), 2)):
            ml.warning('CHEBFUN:legpts:domain', 'Piecewise intervals are not supported and will be ignored.')
            interval = ml.ml_get(interval, ml.ml_horzcat(1, ml.ml_end(interval, 0, 1)))
        if ml.ml_bool(ml.ml_lt(n, 0)):
            ml.error('CHEBFUN:jacpts:n', 'First input should be a positive number.')
        elif ml.ml_bool(ml.ml_eq(n, 0)):
            x = ml.ml_empty()
            w = ml.ml_empty()
            v = ml.ml_empty()
            return ml.ml_return_n(_nargout, x, w, v)
        elif ml.ml_bool(ml.ml_eq(n, 1)):
            x0 = ml.ml_mrdivide(ml.ml_sub(b, a), ml.ml_add(ml.ml_add(a, b), 2))
            x = ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(ml.diff(interval), 2), ml.ml_add(x0, 1)), ml.ml_get(interval, 1))
            w = ml.ml_mtimes(ml.ml_power(ml.diff(interval), ml.ml_add(ml.ml_add(a, b), 1)), ml.beta(ml.ml_add(a, 1), ml.ml_add(b, 1)))
            v = 1
            return ml.ml_return_n(_nargout, x, w, v)
        if ml.ml_bool(ml.ml_eq(a, b)):
            if ml.ml_bool(ml.ml_eq(a, 0)):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, legpts, n, method)
                x = _out_0
                w = _out_1
                v = _out_2
                _out_0, _out_1 = ml.ml_call_nargout(2, rescale, x, w, interval, a, b)
                x = _out_0
                w = _out_1
                return ml.ml_return_n(_nargout, x, w, v)
            elif ml.ml_bool(ml.ml_eq(a, ml.ml_neg(0.5))):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpts, n, interval, 1)
                x = _out_0
                ignored = _out_1
                v = _out_2
                w = ml.repmat(ml.ml_mrdivide(ml.pi, n), 1, n)
                _out_0, _out_1 = ml.ml_call_nargout(2, rescale, x, w, interval, a, b)
                ignored = _out_0
                w = _out_1
                return ml.ml_return_n(_nargout, x, w, v)
            elif ml.ml_bool(ml.ml_eq(a, 0.5)):
                x = chebpts(ml.ml_add(n, 2), 2)
                x = ml.ml_get(x, ml.ml_colon(2, ml.ml_add(n, 1)))
                w = ml.ml_mtimes(ml.ml_mrdivide(ml.pi, ml.ml_add(n, 1)), ml.ml_transpose(ml.ml_sub(1, ml.ml_power(x, 2))))
                v = ml.ml_sub(1, ml.ml_power(x, 2))
                v = ml.ml_set_cow(v, ml.ml_neg(ml.ml_get(v, ml.ml_colon(2, ml.ml_end(v, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(v, 0, 1), 2))
                _out_0, _out_1 = ml.ml_call_nargout(2, rescale, x, w, interval, a, b)
                x = _out_0
                w = _out_1
                return ml.ml_return_n(_nargout, x, w, v)
            else:
                lambda_ = ml.ml_add(a, 0.5)
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ultrapts, n, lambda_, interval)
                x = _out_0
                w = _out_1
                v = _out_2
                return ml.ml_return_n(_nargout, x, w, v)
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(n, 20)) or ml.ml_bool((ml.ml_bool(ml.ml_lt(n, 100)) and ml.ml_bool(ml.ml_not(method_set)))))) or ml.ml_bool(ml.strcmpi(method, 'rec')))):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, rec, n, a, b)
            x = _out_0
            w = _out_1
            v = _out_2
        elif ml.ml_bool(ml.strcmpi(method, 'GW')):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, gw, n, a, b)
            x = _out_0
            w = _out_1
            v = _out_2
        else:
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, asy, n, a, b)
            x = _out_0
            w = _out_1
            v = _out_2
        if ml.ml_bool(ml.ml_not(ml.strcmpi(method, 'GW'))):
            if ml.ml_bool(ml.ml_ge(n, 100)):
                cte1 = ratioOfGammaFunctions(ml.ml_add(ml.ml_add(n, a), 1), b)
                cte2 = ratioOfGammaFunctions(ml.ml_add(n, 1), b)
                C = ml.ml_mtimes(ml.ml_mpower(2, ml.ml_add(ml.ml_add(a, b), 1)), ml.ml_mrdivide(cte2, cte1))
            else:
                C = ml.ml_mtimes(ml.ml_mpower(2, ml.ml_add(ml.ml_add(a, b), 1)), ml.exp(ml.ml_sub(ml.ml_add(ml.ml_sub(ml.gammaln(ml.ml_add(ml.ml_add(n, a), 1)), ml.gammaln(ml.ml_add(ml.ml_add(ml.ml_add(n, a), b), 1))), ml.gammaln(ml.ml_add(ml.ml_add(n, b), 1))), ml.gammaln(ml.ml_add(n, 1)))))
            w = ml.ml_mtimes(C, w)
        _out_0, _out_1 = ml.ml_call_nargout(2, rescale, x, w, interval, a, b)
        x = _out_0
        w = _out_1
        v = ml.abs(v)
        v = ml.ml_set_cow(v, ml.ml_neg(ml.ml_get(v, ml.ml_colon(2, ml.ml_end(v, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(v, 0, 1), 2))
        v = ml.ml_rdivide(v, ml.max(ml.abs(v)))
        return ml.ml_return_n(_nargout, x, w, v)

def rescale(x: Any = _UNSET, w: Any = _UNSET, interval: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if ml.ml_bool(ml.ml_not(ml.all(ml.ml_eq(interval, ml.ml_horzcat(ml.ml_neg(1), 1))))):
            c1 = ml.ml_mtimes(0.5, ml.sum(interval))
            c2 = ml.ml_mtimes(0.5, ml.diff(interval))
            w = ml.ml_mtimes(ml.ml_mpower(c2, ml.ml_add(ml.ml_add(a, b), 1)), w)
            x = ml.ml_add(c1, ml.ml_mtimes(c2, x))
        return ml.ml_return_n(_nargout, x, w)

def ratioOfGammaFunctions(m: Any = _UNSET, delta: Any = _UNSET) -> Any:
    cte = ml.ml_empty()
    ds = ml.ml_mrdivide(ml.ml_mtimes(0.5, ml.ml_mpower(delta, 2)), ml.ml_sub(m, 1))
    s = ds
    j = 1
    while ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_mrdivide(ds, s)), ml.ml_mrdivide(ml.eps, 100))):
        j = ml.ml_add(j, 1)
        ds = ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_neg(delta), ml.ml_sub(j, 1)), ml.ml_add(j, 1)), ml.ml_sub(m, 1)), ds)
        s = ml.ml_add(s, ds)
    p2 = ml.ml_mtimes(ml.ml_mtimes(ml.exp(s), ml.sqrt(ml.ml_add(1, ml.ml_mrdivide(delta, ml.ml_sub(m, 1))))), ml.ml_mpower(ml.ml_sub(m, 1), delta))
    g = ml.ml_horzcat(1, ml.ml_mrdivide(1, 12), ml.ml_mrdivide(1, 288), ml.ml_mrdivide(ml.ml_neg(139), 51840), ml.ml_mrdivide(ml.ml_neg(571), 2488320), ml.ml_mrdivide(163879, 209018880), ml.ml_mrdivide(5246819, 75246796800), ml.ml_mrdivide(ml.ml_neg(534703531), 902961561600), ml.ml_mrdivide(ml.ml_neg(4483131259), 86684309913600), ml.ml_mrdivide(432261921612371, 514904800886784000))
    f = (lambda g=g: (lambda z: ml.sum(ml.ml_times(g, ml.ml_horzcat(1, ml.cumprod(ml.ml_rdivide(ml.ones(1, 9), z)))))))()
    cte = ml.ml_mtimes(p2, ml.ml_mrdivide(ml.ml_get(f, ml.ml_sub(ml.ml_add(m, delta), 1)), ml.ml_get(f, ml.ml_sub(m, 1))))
    return cte

def gw(n: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        ab = ml.ml_add(a, b)
        ii = ml.ml_ctranspose(ml.ml_colon(2, ml.ml_sub(n, 1)))
        abi = ml.ml_add(ml.ml_mtimes(2, ii), ab)
        aa = ml.ml_vertcat(ml.ml_mrdivide(ml.ml_sub(b, a), ml.ml_add(2, ab)), ml.ml_rdivide(ml.ml_sub(ml.ml_mpower(b, 2), ml.ml_mpower(a, 2)), ml.ml_times(ml.ml_sub(abi, 2), abi)), ml.ml_rdivide(ml.ml_sub(ml.ml_mpower(b, 2), ml.ml_mpower(a, 2)), ml.ml_times(ml.ml_add(ml.ml_sub(ml.ml_mtimes(2, n), 2), ab), ml.ml_add(ml.ml_mtimes(2, n), ab))))
        bb = ml.ml_vertcat(ml.ml_mrdivide(ml.ml_mtimes(2, ml.sqrt(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_add(1, a), ml.ml_add(1, b)), ml.ml_add(ab, 3)))), ml.ml_add(ab, 2)), ml.ml_rdivide(ml.ml_mtimes(2, ml.sqrt(ml.ml_rdivide(ml.ml_times(ml.ml_times(ml.ml_times(ii, ml.ml_add(ii, a)), ml.ml_add(ii, b)), ml.ml_add(ii, ab)), ml.ml_sub(ml.ml_power(abi, 2), 1)))), abi))
        TT = ml.ml_add(ml.ml_add(ml.diag(bb, 1), ml.diag(aa)), ml.diag(bb, ml.ml_neg(1)))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.eig, TT)
        V = _out_0
        x = _out_1
        x = ml.diag(x)
        w = ml.ml_mtimes(ml.ml_mtimes(ml.ml_power(ml.ml_get(V, 1, ml.ML_COLON), 2), ml.ml_mpower(2, ml.ml_add(ab, 1))), ml.beta(ml.ml_add(a, 1), ml.ml_add(b, 1)))
        v = ml.ml_times(ml.sqrt(ml.ml_sub(1, ml.ml_power(x, 2))), ml.ml_ctranspose(ml.abs(ml.ml_get(V, 1, ml.ML_COLON))))
        return ml.ml_return_n(_nargout, x, w, v)

def rec(n: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, rec_main, n, a, b, 1)
        x1 = _out_0
        ders1 = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, rec_main, n, b, a, 0)
        x2 = _out_0
        ders2 = _out_1
        x = ml.ml_vertcat(ml.ml_neg(ml.ml_get(x2, ml.ml_colon(ml.ml_end(x2, 0, 1), 1, ml.ml_neg(1)))), x1)
        ders = ml.ml_vertcat(ml.ml_get(ders2, ml.ml_colon(ml.ml_end(ders2, 0, 1), 1, ml.ml_neg(1))), ders1)
        w = ml.ml_rdivide(1, ml.ml_ctranspose(ml.ml_times(ml.ml_sub(1, ml.ml_power(x, 2)), ml.ml_power(ders, 2))))
        v = ml.ml_rdivide(1, ders)
        return ml.ml_return_n(_nargout, x, w, v)

def rec_main(n: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET, flag: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        PP = ml.ml_empty()
        if ml.ml_bool(flag):
            r = ml.ml_colon(ml.ceil(ml.ml_mrdivide(n, 2)), 1, ml.ml_neg(1))
        else:
            r = ml.ml_colon(ml.floor(ml.ml_mrdivide(n, 2)), 1, ml.ml_neg(1))
        C = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_sub(ml.ml_add(ml.ml_mtimes(2, r), a), 0.5), ml.pi), ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_mtimes(2, n), a), b), 1))
        T = ml.ml_add(C, ml.ml_mtimes(ml.ml_mrdivide(1, ml.ml_mpower(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_mtimes(2, n), a), b), 1), 2)), ml.ml_sub(ml.ml_mtimes(ml.ml_sub(0.25, ml.ml_mpower(a, 2)), ml.cot(ml.ml_mtimes(0.5, C))), ml.ml_mtimes(ml.ml_sub(0.25, ml.ml_mpower(b, 2)), ml.tan(ml.ml_mtimes(0.5, C))))))
        x = ml.ml_transpose(ml.cos(T))
        dx = ml.inf
        l = 0
        while ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.norm(dx, ml.inf), ml.ml_mrdivide(ml.sqrt(ml.eps), 1000))) and ml.ml_bool(ml.ml_lt(l, 10)))):
            l = ml.ml_add(l, 1)
            _out_0, _out_1 = ml.ml_call_nargout(2, eval_Jac, x, n, a, b)
            P = _out_0
            PP = _out_1
            dx = ml.ml_rdivide(ml.ml_neg(P), PP)
            x = ml.ml_add(x, dx)
        _out_0, _out_1 = ml.ml_call_nargout(2, eval_Jac, x, n, a, b)
        ignored = _out_0
        PP = _out_1
        return ml.ml_return_n(_nargout, x, PP)

def eval_Jac(x: Any = _UNSET, n: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        P = ml.ml_empty()
        Pp = ml.ml_empty()
        ab = ml.ml_add(a, b)
        P = ml.ml_mtimes(0.5, ml.ml_add(ml.ml_sub(a, b), ml.ml_mtimes(ml.ml_add(ab, 2), x)))
        Pm1 = 1
        Pp = ml.ml_mtimes(0.5, ml.ml_add(ab, 2))
        Ppm1 = 0
        if ml.ml_bool(ml.ml_eq(n, 0)):
            P = Pm1
            Pp = Ppm1
        for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(n, 1))):
            A = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.ml_add(k, 1)), ml.ml_add(ml.ml_add(k, ab), 1)), ml.ml_add(ml.ml_mtimes(2, k), ab))
            B = ml.ml_mtimes(ml.ml_add(ml.ml_add(ml.ml_mtimes(2, k), ab), 1), ml.ml_sub(ml.ml_mpower(a, 2), ml.ml_mpower(b, 2)))
            C = ml.prod(ml.ml_add(ml.ml_add(ml.ml_mtimes(2, k), ab), ml.ml_ctranspose(ml.ml_colon(0, 2))))
            D = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.ml_add(k, a)), ml.ml_add(k, b)), ml.ml_add(ml.ml_add(ml.ml_mtimes(2, k), ab), 2))
            Pa1 = ml.ml_mrdivide(ml.ml_sub(ml.ml_times(ml.ml_add(B, ml.ml_mtimes(C, x)), P), ml.ml_mtimes(D, Pm1)), A)
            Ppa1 = ml.ml_mrdivide(ml.ml_sub(ml.ml_add(ml.ml_times(ml.ml_add(B, ml.ml_mtimes(C, x)), Pp), ml.ml_mtimes(C, P)), ml.ml_mtimes(D, Ppm1)), A)
            Pm1 = P
            P = Pa1
            Ppm1 = Pp
            Pp = Ppa1
        return ml.ml_return_n(_nargout, P, Pp)

def asy(n: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        if ml.ml_bool(ml.ml_le(n, 20)):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, asy2, n, a, b, ml.ceil(ml.ml_mrdivide(n, 2)))
            xbdy = _out_0
            wbdy = _out_1
            vbdy = _out_2
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, asy2, n, b, a, ml.floor(ml.ml_mrdivide(n, 2)))
            xbdy2 = _out_0
            wbdy2 = _out_1
            vbdy2 = _out_2
            x = ml.ml_vertcat(ml.ml_neg(ml.ml_get(xbdy2, ml.ml_colon(ml.ml_end(xbdy2, 0, 1), 1, ml.ml_neg(1)))), xbdy)
            w = ml.ml_horzcat(ml.ml_get(wbdy2, ml.ml_colon(ml.ml_end(wbdy2, 0, 1), 1, ml.ml_neg(1))), wbdy)
            v = ml.ml_vertcat(ml.ml_get(vbdy2, ml.ml_colon(ml.ml_end(vbdy2, 0, 1), 1, ml.ml_neg(1))), vbdy)
            return ml.ml_return_n(_nargout, x, w, v)
        nbdy = 10
        bdyidx1 = ml.ml_colon(ml.ml_sub(n, ml.ml_sub(nbdy, 1)), n)
        bdyidx2 = ml.ml_colon(nbdy, 1, ml.ml_neg(1))
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, asy1, n, a, b, nbdy)
        x = _out_0
        w = _out_1
        v = _out_2
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, asy2, n, a, b, nbdy)
        xbdy = _out_0
        wbdy = _out_1
        vbdy = _out_2
        x = ml.ml_set_cow(x, xbdy, bdyidx1)
        w = ml.ml_set_cow(w, wbdy, bdyidx1)
        v = ml.ml_set_cow(v, vbdy, bdyidx1)
        if ml.ml_bool(ml.ml_ne(a, b)):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, asy2, n, b, a, nbdy)
            xbdy = _out_0
            wbdy = _out_1
            vbdy = _out_2
        x = ml.ml_set_cow(x, ml.ml_neg(xbdy), bdyidx2)
        w = ml.ml_set_cow(w, wbdy, bdyidx2)
        v = ml.ml_set_cow(v, vbdy, bdyidx2)
        return ml.ml_return_n(_nargout, x, w, v)

def asy1(n: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET, nbdy: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        K = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_sub(ml.ml_add(ml.ml_mtimes(2, ml.ml_colon(n, 1, ml.ml_neg(1))), a), 0.5), ml.pi), ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_mtimes(2, n), a), b), 1))
        tt = ml.ml_add(K, ml.ml_mtimes(ml.ml_mrdivide(1, ml.ml_mpower(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_mtimes(2, n), a), b), 1), 2)), ml.ml_sub(ml.ml_mtimes(ml.ml_sub(0.25, ml.ml_mpower(a, 2)), ml.cot(ml.ml_mtimes(0.5, K))), ml.ml_mtimes(ml.ml_sub(0.25, ml.ml_mpower(b, 2)), ml.tan(ml.ml_mtimes(0.5, K))))))
        t = ml.ml_get(tt, ml.ml_le(tt, ml.ml_mrdivide(ml.pi, 2)))
        mint = ml.ml_get(t, ml.ml_add(ml.ml_sub(ml.ml_end(t, 0, 1), nbdy), 1))
        idx = ml.ml_colon(1, ml.max(ml.ml_sub(ml.find(ml.ml_lt(t, mint), 1), 1), 1))
        dt = ml.inf
        j = 0
        while ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.norm(dt, ml.inf), ml.ml_mrdivide(ml.sqrt(ml.eps), 100))) and ml.ml_bool(ml.ml_lt(j, 10)))):
            _out_0, _out_1 = ml.ml_call_nargout(2, feval_asy1, n, a, b, t, idx, 0)
            vals = _out_0
            ders = _out_1
            dt = ml.ml_rdivide(vals, ders)
            t = ml.ml_add(t, dt)
            j = ml.ml_add(j, 1)
            dt = ml.ml_get(dt, idx)
        _out_0, _out_1 = ml.ml_call_nargout(2, feval_asy1, n, a, b, t, idx, 1)
        vals = _out_0
        ders = _out_1
        t = ml.ml_add(t, ml.ml_rdivide(vals, ders))
        x = ml.cos(t)
        w = ml.ml_rdivide(1, ml.ml_power(ders, 2))
        v = ml.ml_rdivide(ml.sin(t), ders)
        tmp = a
        a = b
        b = tmp
        t = ml.ml_sub(ml.pi, ml.ml_get(tt, ml.ml_colon(1, ml.ml_sub(n, ml.length(x)))))
        mint = ml.ml_get(t, nbdy)
        idx = ml.ml_colon(ml.max(ml.find(ml.ml_gt(t, mint), 1), 1), ml.numel(t))
        dt = ml.inf
        j = 0
        while ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.norm(dt, ml.inf), ml.ml_mrdivide(ml.sqrt(ml.eps), 100))) and ml.ml_bool(ml.ml_lt(j, 10)))):
            _out_0, _out_1 = ml.ml_call_nargout(2, feval_asy1, n, a, b, t, idx, 0)
            vals = _out_0
            ders = _out_1
            dt = ml.ml_rdivide(vals, ders)
            t = ml.ml_add(t, dt)
            j = ml.ml_add(j, 1)
            dt = ml.ml_get(dt, idx)
        _out_0, _out_1 = ml.ml_call_nargout(2, feval_asy1, n, a, b, t, idx, 1)
        vals = _out_0
        ders = _out_1
        t = ml.ml_add(t, ml.ml_rdivide(vals, ders))
        x = ml.ml_transpose(ml.ml_horzcat(ml.ml_neg(ml.cos(t)), x))
        w = ml.ml_horzcat(ml.ml_rdivide(1, ml.ml_power(ders, 2)), w)
        v = ml.ml_transpose(ml.ml_horzcat(ml.ml_rdivide(ml.sin(t), ders), v))
        return ml.ml_return_n(_nargout, x, w, v)

def feval_asy1(n: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET, t: Any = _UNSET, idx: Any = _UNSET, flag: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        vals = ml.ml_empty()
        ders = ml.ml_empty()
        P1 = ml.ml_empty()
        P2 = ml.ml_empty()
        SC = ml.ml_empty()
        cosA = ml.ml_empty()
        tmp = ml.ml_empty()
        M = 20
        onesT = ml.ones(1, ml.length(t))
        onesM = ml.ones(M, 1)
        MM = ml.ml_transpose(ml.ml_colon(0, ml.ml_sub(M, 1)))
        alpha = ml.ml_sub(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(0.5, ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_mtimes(2, n), a), b), 1), MM)), onesT), ml.ml_mtimes(onesM, t)), ml.ml_mtimes(ml.ml_mtimes(0.5, ml.ml_add(a, 0.5)), ml.pi))
        cosA = ml.cos(alpha)
        sinA = ml.sin(alpha)
        if ml.ml_bool(flag):
            k = ml.ml_colon(1, ml.numel(t))
            if ml.ml_bool(ml.ml_eq(ml.ml_get(idx, 1), 1)):
                k = ml.fliplr(k)
            ta = ml.double(ml.single(t))
            tb = ml.ml_sub(t, ta)
            hi = ml.ml_mtimes(n, ta)
            lo = ml.ml_add(ml.ml_mtimes(n, tb), ml.ml_mtimes(ml.ml_mtimes(ml.ml_add(ml.ml_add(a, b), 1), 0.5), t))
            pia = 3.1415927410125732
            pib = ml.ml_neg(8.742278000372485e-08)
            dh = ml.ml_sub(ml.ml_sub(ml.ml_add(ml.ml_sub(hi, ml.ml_mtimes(ml.ml_sub(k, 0.25), pia)), lo), ml.ml_mtimes(ml.ml_mtimes(0.5, a), pia)), ml.ml_mtimes(ml.ml_add(ml.ml_sub(k, 0.25), ml.ml_mtimes(0.5, a)), pib))
            tmp = 0
            sgn = 1
            fact = 1
            DH = dh
            dh2 = ml.ml_times(dh, dh)
            for j in ml.ml_iter(ml.ml_colon(0, 20)):
                dc = ml.ml_mrdivide(ml.ml_mtimes(sgn, DH), fact)
                tmp = ml.ml_add(tmp, dc)
                sgn = ml.ml_neg(sgn)
                fact = ml.ml_mtimes(ml.ml_mtimes(fact, ml.ml_add(ml.ml_mtimes(2, j), 3)), ml.ml_add(ml.ml_mtimes(2, j), 2))
                DH = ml.ml_times(DH, dh2)
                if ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(dc, idx), ml.inf), ml.ml_mrdivide(ml.eps, 2000))):
                    break
            tmp = ml.ml_set_cow(tmp, ml.ml_neg(ml.ml_get(tmp, ml.ml_colon(2, ml.ml_end(tmp, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(tmp, 0, 1), 2))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.ml_get(tmp, idx)))
            loc = _out_1
            tmp = ml.ml_mtimes(ml.sign(ml.ml_mtimes(ml.ml_get(cosA, 1, ml.ml_get(idx, loc)), ml.ml_get(tmp, ml.ml_get(idx, loc)))), tmp)
            cosA = ml.ml_set_cow(cosA, tmp, 1, ml.ML_COLON)
        sinT = ml.ml_mtimes(onesM, ml.sin(t))
        cosT = ml.ml_mtimes(onesM, ml.cos(t))
        cosA2 = ml.ml_add(ml.ml_times(cosA, cosT), ml.ml_times(sinA, sinT))
        sinA2 = ml.ml_sub(ml.ml_times(sinA, cosT), ml.ml_times(cosA, sinT))
        one = ml.ones(1, ml.length(t))
        sinT = ml.ml_vertcat(one, ml.cumprod(ml.ml_mtimes(ml.ml_get(onesM, ml.ml_colon(2, ml.ml_end(onesM, 0, 1))), ml.ml_mtimes(0.5, ml.csc(ml.ml_mtimes(0.5, t))))))
        cosT = ml.ml_mtimes(0.5, ml.sec(ml.ml_mtimes(0.5, t)))
        j = ml.ml_colon(0, ml.ml_sub(M, 2))
        vec = ml.ml_rdivide(ml.ml_rdivide(ml.ml_times(ml.ml_add(ml.ml_add(0.5, a), j), ml.ml_add(ml.ml_sub(0.5, a), j)), ml.ml_add(j, 1)), ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_mtimes(2, n), a), b), j), 2))
        P1 = ml.ml_horzcat(1, ml.cumprod(vec))
        P1 = ml.ml_set_cow(P1, ml.ml_neg(ml.ml_get(P1, ml.ml_colon(3, ml.ml_end(P1, 0, 1), 4))), ml.ml_colon(3, ml.ml_end(P1, 0, 1), 4))
        P1 = ml.ml_set_cow(P1, ml.ml_neg(ml.ml_get(P1, ml.ml_colon(4, ml.ml_end(P1, 0, 1), 4))), ml.ml_colon(4, ml.ml_end(P1, 0, 1), 4))
        P2 = ml.eye(M)
        for l in ml.ml_iter(ml.ml_colon(0, ml.ml_sub(M, 1))):
            j = ml.ml_colon(0, ml.ml_sub(ml.ml_sub(M, l), 2))
            vec = ml.ml_rdivide(ml.ml_rdivide(ml.ml_times(ml.ml_add(ml.ml_add(0.5, b), j), ml.ml_add(ml.ml_sub(0.5, b), j)), ml.ml_add(j, 1)), ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_mtimes(2, n), a), b), j), l), 2))
            P2 = ml.ml_set_cow(P2, ml.cumprod(vec), ml.ml_add(ml.ml_add(l, 1), ml.ml_colon(1, ml.length(j))), ml.ml_add(l, 1))
        PHI = ml.ml_times(ml.repmat(P1, M, 1), P2)
        j = ml.ml_colon(0, ml.ml_sub(M, 2))
        vec = ml.ml_rdivide(ml.ml_rdivide(ml.ml_times(ml.ml_add(ml.ml_add(0.5, a), j), ml.ml_add(ml.ml_sub(0.5, a), j)), ml.ml_add(j, 1)), ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(n, 1)), a), b), j), 2))
        P1 = ml.ml_horzcat(1, ml.cumprod(vec))
        P1 = ml.ml_set_cow(P1, ml.ml_neg(ml.ml_get(P1, ml.ml_colon(3, ml.ml_end(P1, 0, 1), 4))), ml.ml_colon(3, ml.ml_end(P1, 0, 1), 4))
        P1 = ml.ml_set_cow(P1, ml.ml_neg(ml.ml_get(P1, ml.ml_colon(4, ml.ml_end(P1, 0, 1), 4))), ml.ml_colon(4, ml.ml_end(P1, 0, 1), 4))
        P2 = ml.eye(M)
        for l in ml.ml_iter(ml.ml_colon(0, ml.ml_sub(M, 1))):
            j = ml.ml_colon(0, ml.ml_sub(ml.ml_sub(M, l), 2))
            vec = ml.ml_rdivide(ml.ml_rdivide(ml.ml_times(ml.ml_add(ml.ml_add(0.5, b), j), ml.ml_add(ml.ml_sub(0.5, b), j)), ml.ml_add(j, 1)), ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(n, 1)), a), b), j), l), 2))
            P2 = ml.ml_set_cow(P2, ml.cumprod(vec), ml.ml_add(ml.ml_add(l, 1), ml.ml_colon(1, ml.length(j))), ml.ml_add(l, 1))
        PHI2 = ml.ml_times(ml.repmat(P1, M, 1), P2)
        S = 0
        S2 = 0
        SC = sinT
        for m in ml.ml_iter(ml.ml_colon(0, ml.ml_sub(M, 1))):
            l = ml.ml_colon(0, m, 2)
            phi = ml.ml_get(PHI, ml.ml_add(m, 1), ml.ml_add(l, 1))
            dS1 = ml.ml_times(ml.ml_mtimes(phi, ml.ml_get(SC, ml.ml_add(l, 1), ml.ML_COLON)), ml.ml_get(cosA, ml.ml_add(m, 1), ml.ML_COLON))
            phi2 = ml.ml_get(PHI2, ml.ml_add(m, 1), ml.ml_add(l, 1))
            dS12 = ml.ml_times(ml.ml_mtimes(phi2, ml.ml_get(SC, ml.ml_add(l, 1), ml.ML_COLON)), ml.ml_get(cosA2, ml.ml_add(m, 1), ml.ML_COLON))
            l = ml.ml_colon(1, m, 2)
            phi = ml.ml_get(PHI, ml.ml_add(m, 1), ml.ml_add(l, 1))
            dS2 = ml.ml_times(ml.ml_mtimes(phi, ml.ml_get(SC, ml.ml_add(l, 1), ml.ML_COLON)), ml.ml_get(sinA, ml.ml_add(m, 1), ml.ML_COLON))
            phi2 = ml.ml_get(PHI2, ml.ml_add(m, 1), ml.ml_add(l, 1))
            dS22 = ml.ml_times(ml.ml_mtimes(phi2, ml.ml_get(SC, ml.ml_add(l, 1), ml.ML_COLON)), ml.ml_get(sinA2, ml.ml_add(m, 1), ml.ML_COLON))
            if ml.ml_bool((ml.ml_bool(ml.ml_gt(m, 10)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_add(ml.ml_get(dS1, idx), ml.ml_get(dS2, idx)), ml.inf), ml.ml_mrdivide(ml.eps, 100))))):
                break
            S = ml.ml_add(ml.ml_add(S, dS1), dS2)
            S2 = ml.ml_add(ml.ml_add(S2, dS12), dS22)
            SC = ml.ml_set_cow(SC, ml.bsxfun(ml.ml_times, ml.ml_get(SC, ml.ml_colon(1, ml.ml_add(m, 1)), ml.ML_COLON), cosT), ml.ml_colon(1, ml.ml_add(m, 1)), ml.ML_COLON)
        dsa = ml.ml_mrdivide(ml.ml_mtimes(0.5, ml.ml_mpower(a, 2)), n)
        dsb = ml.ml_mrdivide(ml.ml_mtimes(0.5, ml.ml_mpower(b, 2)), n)
        dsab = ml.ml_mrdivide(ml.ml_mtimes(0.25, ml.ml_mpower(ml.ml_add(a, b), 2)), n)
        ds = ml.ml_sub(ml.ml_add(dsa, dsb), dsab)
        s = ds
        j = 1
        dsold = ds
        while ml.ml_bool(ml.ml_gt(ml.ml_add(ml.abs(ml.ml_mrdivide(ds, s)), dsold), ml.ml_mrdivide(ml.eps, 10))):
            dsold = ml.abs(ml.ml_mrdivide(ds, s))
            j = ml.ml_add(j, 1)
            tmp = ml.ml_mrdivide(ml.ml_mrdivide(ml.ml_neg(ml.ml_sub(j, 1)), ml.ml_add(j, 1)), n)
            dsa = ml.ml_mtimes(ml.ml_mtimes(tmp, dsa), a)
            dsb = ml.ml_mtimes(ml.ml_mtimes(tmp, dsb), b)
            dsab = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(0.5, tmp), dsab), ml.ml_add(a, b))
            ds = ml.ml_sub(ml.ml_add(dsa, dsb), dsab)
            s = ml.ml_add(s, ds)
        p2 = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.exp(s), ml.sqrt(ml.ml_mtimes(2, ml.pi))), ml.sqrt(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_add(n, a), ml.ml_add(n, b)), ml.ml_add(ml.ml_add(ml.ml_mtimes(2, n), a), b)))), ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_mtimes(2, n), a), b), 1))
        g = ml.ml_horzcat(1, ml.ml_mrdivide(1, 12), ml.ml_mrdivide(1, 288), ml.ml_mrdivide(ml.ml_neg(139), 51840), ml.ml_mrdivide(ml.ml_neg(571), 2488320), ml.ml_mrdivide(163879, 209018880), ml.ml_mrdivide(5246819, 75246796800), ml.ml_mrdivide(ml.ml_neg(534703531), 902961561600), ml.ml_mrdivide(ml.ml_neg(4483131259), 86684309913600), ml.ml_mrdivide(432261921612371, 514904800886784000))
        f = (lambda g=g: (lambda z: ml.sum(ml.ml_times(g, ml.ml_horzcat(1, ml.cumprod(ml.ml_rdivide(ml.ones(1, 9), z)))))))()
        C = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(p2, ml.ml_mrdivide(ml.ml_mtimes(ml.ml_get(f, ml.ml_add(n, a)), ml.ml_get(f, ml.ml_add(n, b))), ml.ml_get(f, ml.ml_add(ml.ml_add(ml.ml_mtimes(2, n), a), b)))), 2), ml.pi)
        C2 = ml.ml_rdivide(ml.ml_times(ml.ml_mtimes(C, ml.ml_add(ml.ml_add(a, b), ml.ml_mtimes(2, n))), ml.ml_add(ml.ml_add(ml.ml_add(a, b), 1), ml.ml_mtimes(2, n))), ml.ml_times(ml.ml_mtimes(4, ml.ml_add(a, n)), ml.ml_add(b, n)))
        vals = ml.ml_mtimes(C, S)
        S2 = ml.ml_mtimes(C2, S2)
        ders = ml.ml_rdivide(ml.ml_mrdivide(ml.ml_add(ml.ml_times(ml.ml_mtimes(n, ml.ml_sub(ml.ml_sub(a, b), ml.ml_mtimes(ml.ml_add(ml.ml_add(ml.ml_mtimes(2, n), a), b), ml.cos(t)))), vals), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.ml_add(n, a)), ml.ml_add(n, b)), S2)), ml.ml_add(ml.ml_add(ml.ml_mtimes(2, n), a), b)), ml.sin(t))
        denom = ml.ml_rdivide(1, ml.real(ml.ml_times(ml.ml_power(ml.sin(ml.ml_mrdivide(t, 2)), ml.ml_add(a, 0.5)), ml.ml_power(ml.cos(ml.ml_mrdivide(t, 2)), ml.ml_add(b, 0.5)))))
        vals = ml.ml_times(vals, denom)
        ders = ml.ml_times(ders, denom)
        return ml.ml_return_n(_nargout, vals, ders)

def asy2(n: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET, npts: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        def feval_asy2(n: Any = _UNSET, t: Any = _UNSET, flag: Any = _UNSET) -> Any:
            _nargout = ml.nargout()
            with ml.nargout_context(1):
                vals = ml.ml_empty()
                ders = ml.ml_empty()
                rho2 = ml.ml_add(n, ml.ml_mtimes(0.5, ml.ml_sub(ml.ml_add(a, b), 1)))
                A = ml.ml_sub(0.25, ml.ml_mpower(a, 2))
                B = ml.ml_sub(0.25, ml.ml_mpower(b, 2))
                Ja = ml.besselj(a, ml.ml_mtimes(rho, t), 0)
                Jb = ml.besselj(ml.ml_add(a, 1), ml.ml_mtimes(rho, t), 0)
                Jbb = ml.besselj(ml.ml_add(a, 1), ml.ml_mtimes(rho2, t), 0)
                if ml.ml_bool(ml.ml_not(flag)):
                    Jab = ml.besselj(a, ml.ml_mtimes(rho2, t), 0)
                else:
                    Jab = besselTaylor(ml.ml_neg(t), ml.ml_mtimes(rho, t), a)
                gt = ml.ml_sub(ml.ml_mtimes(A, ml.ml_sub(ml.cot(ml.ml_mrdivide(t, 2)), ml.ml_rdivide(2, t))), ml.ml_mtimes(B, ml.tan(ml.ml_mrdivide(t, 2))))
                gtdx = ml.ml_sub(ml.ml_mtimes(A, ml.ml_sub(ml.ml_rdivide(2, ml.ml_power(t, 2)), ml.ml_mtimes(0.5, ml.ml_power(ml.csc(ml.ml_mrdivide(t, 2)), 2)))), ml.ml_mtimes(ml.ml_mtimes(0.5, B), ml.ml_power(ml.sec(ml.ml_mrdivide(t, 2)), 2)))
                tB0 = ml.ml_mtimes(0.25, gt)
                A10 = ml.ml_mrdivide(ml.ml_mtimes(a, ml.ml_add(A, ml.ml_mtimes(3, B))), 24)
                A1 = ml.ml_sub(ml.ml_sub(ml.ml_sub(ml.ml_mrdivide(gtdx, 8), ml.ml_rdivide(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_add(1, ml.ml_mtimes(2, a)), 8), gt), t)), ml.ml_mrdivide(ml.ml_power(gt, 2), 32)), A10)
                tB1t = ml.ml_get(tB1, t)
                A2t = ml.ml_get(A2, t)
                vals = ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(Ja, ml.ml_mrdivide(ml.ml_times(Jb, tB0), rho)), ml.ml_mrdivide(ml.ml_times(Ja, A1), ml.ml_mpower(rho, 2))), ml.ml_mrdivide(ml.ml_times(Jb, tB1t), ml.ml_mpower(rho, 3))), ml.ml_mrdivide(ml.ml_times(Ja, A2t), ml.ml_mpower(rho, 4)))
                vals2 = ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(Jab, ml.ml_mrdivide(ml.ml_times(Jbb, tB0), rho2)), ml.ml_mrdivide(ml.ml_times(Jab, A1), ml.ml_mpower(rho2, 2))), ml.ml_mrdivide(ml.ml_times(Jbb, tB1t), ml.ml_mpower(rho2, 3))), ml.ml_mrdivide(ml.ml_times(Jab, A2t), ml.ml_mpower(rho2, 4)))
                tB2t = ml.ml_get(tB2, t)
                A3t = ml.ml_get(A3, t)
                vals = ml.ml_add(ml.ml_add(vals, ml.ml_mrdivide(ml.ml_times(Jb, tB2t), ml.ml_mpower(rho, 5))), ml.ml_mrdivide(ml.ml_times(Ja, A3t), ml.ml_mpower(rho, 6)))
                vals2 = ml.ml_add(ml.ml_add(vals2, ml.ml_mrdivide(ml.ml_times(Jbb, tB2t), ml.ml_mpower(rho2, 5))), ml.ml_mrdivide(ml.ml_times(Jab, A3t), ml.ml_mpower(rho2, 6)))
                ds = ml.ml_mrdivide(ml.ml_mtimes(0.5, ml.ml_mpower(a, 2)), n)
                s = ds
                jj = 1
                while ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_mrdivide(ds, s)), ml.ml_mrdivide(ml.eps, 10))):
                    jj = ml.ml_add(jj, 1)
                    ds = ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mrdivide(ml.ml_neg(ml.ml_sub(jj, 1)), ml.ml_add(jj, 1)), n), ml.ml_mtimes(ds, a))
                    s = ml.ml_add(s, ds)
                p2 = ml.ml_mtimes(ml.ml_mtimes(ml.exp(s), ml.sqrt(ml.ml_mrdivide(ml.ml_add(n, a), n))), ml.ml_mpower(ml.ml_mrdivide(n, rho), a))
                g = ml.ml_horzcat(1, ml.ml_mrdivide(1, 12), ml.ml_mrdivide(1, 288), ml.ml_mrdivide(ml.ml_neg(139), 51840), ml.ml_mrdivide(ml.ml_neg(571), 2488320), ml.ml_mrdivide(163879, 209018880), ml.ml_mrdivide(5246819, 75246796800), ml.ml_mrdivide(ml.ml_neg(534703531), 902961561600), ml.ml_mrdivide(ml.ml_neg(4483131259), 86684309913600), ml.ml_mrdivide(432261921612371, 514904800886784000))
                f = (lambda g=g: (lambda z: ml.sum(ml.ml_times(g, ml.ml_horzcat(1, ml.cumprod(ml.ml_rdivide(ml.ones(1, 9), z)))))))()
                C = ml.ml_mrdivide(ml.ml_mtimes(p2, ml.ml_mrdivide(ml.ml_get(f, ml.ml_add(n, a)), ml.ml_get(f, n))), ml.sqrt(2))
                valstmp = ml.ml_mtimes(C, vals)
                denom = ml.ml_times(ml.ml_power(ml.sin(ml.ml_mrdivide(t, 2)), ml.ml_add(a, 0.5)), ml.ml_power(ml.cos(ml.ml_mrdivide(t, 2)), ml.ml_add(b, 0.5)))
                vals = ml.ml_rdivide(ml.ml_times(ml.sqrt(t), valstmp), denom)
                C2 = ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(C, n), ml.ml_add(n, a)), ml.ml_mpower(ml.ml_mrdivide(rho, rho2), a))
                ders = ml.ml_mrdivide(ml.ml_add(ml.ml_times(ml.ml_mtimes(n, ml.ml_sub(ml.ml_sub(a, b), ml.ml_mtimes(ml.ml_add(ml.ml_add(ml.ml_mtimes(2, n), a), b), ml.cos(t)))), valstmp), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.ml_add(n, a)), ml.ml_add(n, b)), C2), vals2)), ml.ml_add(ml.ml_add(ml.ml_mtimes(2, n), a), b))
                ders = ml.ml_times(ders, ml.ml_rdivide(ml.sqrt(t), ml.ml_times(denom, ml.sin(t))))
                return ml.ml_return_n(_nargout, vals, ders)

        smallK = ml.min(30, npts)
        jk = besselroots(a, ml.min(npts, smallK))
        if ml.ml_bool(ml.ml_gt(npts, smallK)):
            mu = ml.ml_mtimes(4, ml.ml_mpower(a, 2))
            a8 = ml.ml_mtimes(ml.ml_mtimes(8, ml.ml_sub(ml.ml_add(ml.ml_transpose(ml.ml_colon(ml.ml_add(ml.length(jk), 1), npts)), ml.ml_mtimes(0.5, a)), 0.25)), ml.pi)
            jk2 = ml.ml_sub(ml.ml_sub(ml.ml_sub(ml.ml_sub(ml.ml_mtimes(0.125, a8), ml.ml_rdivide(ml.ml_sub(mu, 1), a8)), ml.ml_rdivide(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(4, ml.ml_sub(mu, 1)), ml.ml_sub(ml.ml_mtimes(7, mu), 31)), 3), ml.ml_power(a8, 3))), ml.ml_rdivide(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(32, ml.ml_sub(mu, 1)), ml.ml_add(ml.ml_sub(ml.ml_mtimes(83, ml.ml_power(mu, 2)), ml.ml_mtimes(982, mu)), 3779)), 15), ml.ml_power(a8, 5))), ml.ml_rdivide(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(64, ml.ml_sub(mu, 1)), ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_mtimes(6949, ml.ml_mpower(mu, 3)), ml.ml_mtimes(153855, ml.ml_mpower(mu, 2))), ml.ml_mtimes(1585743, mu)), 6277237)), 105), ml.ml_power(a8, 7)))
            jk = ml.ml_vertcat(jk, jk2)
        jk = ml.real(ml.ml_get(jk, ml.ml_colon(1, npts)))
        rho = ml.ml_add(n, ml.ml_mtimes(0.5, ml.ml_add(ml.ml_add(a, b), 1)))
        phik = ml.ml_mrdivide(jk, rho)
        t = ml.ml_add(phik, ml.ml_mrdivide(ml.ml_sub(ml.ml_rdivide(ml.ml_mtimes(ml.ml_sub(ml.ml_mpower(a, 2), 0.25), ml.ml_sub(1, ml.ml_times(phik, ml.cot(phik)))), ml.ml_mtimes(2, phik)), ml.ml_mtimes(ml.ml_mtimes(0.25, ml.ml_sub(ml.ml_mpower(a, 2), ml.ml_mpower(b, 2))), ml.tan(ml.ml_mtimes(0.5, phik)))), ml.ml_mpower(rho, 2)))
        if ml.ml_bool(ml.any(ml.ml_gt(t, ml.ml_mrdivide(ml.ml_mtimes(1.1, ml.pi), 2)))):
            ml.warning('CHEBFUN:jacpts:asy2:theta', 'Theta > pi/2. Result may be inaccurate.')
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, asy2_higherterms, a, b, t, n)
        tB1 = _out_0
        A2 = _out_1
        tB2 = _out_2
        A3 = _out_3
        dt = ml.inf
        j = 0
        while ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.norm(dt, ml.inf), ml.ml_mrdivide(ml.sqrt(ml.eps), 200))) and ml.ml_bool(ml.ml_lt(j, 10)))):
            _out_0, _out_1 = ml.ml_call_nargout(2, feval_asy2, n, t, 1)
            vals = _out_0
            ders = _out_1
            dt = ml.ml_rdivide(vals, ders)
            t = ml.ml_add(t, dt)
            j = ml.ml_add(j, 1)
        _out_0, _out_1 = ml.ml_call_nargout(2, feval_asy2, n, t, 1)
        vals = _out_0
        ders = _out_1
        dt = ml.ml_rdivide(vals, ders)
        t = ml.ml_add(t, dt)
        t = ml.ml_get(t, ml.ml_colon(npts, 1, ml.ml_neg(1)))
        ders = ml.ml_get(ders, ml.ml_colon(npts, 1, ml.ml_neg(1)))
        x = ml.cos(t)
        w = ml.ml_transpose(ml.ml_rdivide(1, ml.ml_power(ders, 2)))
        v = ml.ml_rdivide(ml.sin(t), ders)
        return ml.ml_return_n(_nargout, x, w, v)

def besselTaylor(t: Any = _UNSET, z: Any = _UNSET, a: Any = _UNSET) -> Any:
    Ja = ml.ml_empty()
    AA = ml.ml_empty()
    nck = ml.ml_empty()
    npts = ml.numel(t)
    kmax = ml.min(ml.ceil(ml.abs(ml.ml_mrdivide(ml.log(ml.eps), ml.log(ml.norm(t, ml.inf))))), 30)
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

def asy2_higherterms(alph: Any = _UNSET, bet: Any = _UNSET, theta: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        tB1 = ml.ml_empty()
        A2 = ml.ml_empty()
        tB2 = ml.ml_empty()
        A3 = ml.ml_empty()
        tB3 = ml.ml_empty()
        A4 = ml.ml_empty()
        A1p_t = ml.ml_empty()
        A2p_t = ml.ml_empty()
        B0 = ml.ml_empty()
        B0p = ml.ml_empty()
        B1 = ml.ml_empty()
        B2 = ml.ml_empty()
        f = ml.ml_empty()
        g = ml.ml_empty()
        gp = ml.ml_empty()
        gpp = ml.ml_empty()
        v = ml.ml_empty()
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
        if ml.ml_bool(ml.ml_lt(_nargout, 3)):
            tB1 = (lambda t=t, tB1=tB1, v=v: (lambda theta: bary(theta, tB1, t, v)))()
            A2 = (lambda A2=A2, t=t, v=v: (lambda theta: bary(theta, A2, t, v)))()
            return ml.ml_return_n(_nargout, tB1, A2, tB2, A3, tB3, A4)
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
        tB1 = (lambda t=t, tB1=tB1, v=v: (lambda theta: bary(theta, tB1, t, v)))()
        A2 = (lambda A2=A2, t=t, v=v: (lambda theta: bary(theta, A2, t, v)))()
        tB2 = (lambda t=t, tB2=tB2, v=v: (lambda theta: bary(theta, tB2, t, v)))()
        A3 = (lambda A3=A3, t=t, v=v: (lambda theta: bary(theta, A3, t, v)))()
        return ml.ml_return_n(_nargout, tB1, A2, tB2, A3, tB3, A4)
