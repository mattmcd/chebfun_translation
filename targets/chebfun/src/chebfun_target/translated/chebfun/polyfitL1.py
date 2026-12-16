"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/polyfitL1.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
legpts = LazySymbol('chebfun_target.translated.legpts', 'legpts')
ultra2ultra = LazySymbol('chebfun_target.translated.ultra2ultra', 'ultra2ultra')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def polyfitL1(f: Any = _UNSET, n: Any = _UNSET) -> Any:
    p = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_le(ml.length(f), ml.ml_add(n, 1))) and ml.ml_bool(ml.ml_eq(ml.numel(domain(f)), 2)))):
        p = f
        return p
    tol = 1e-10
    _out_0, _out_1 = ml.ml_call_nargout(2, domain, f)
    a = _out_0
    b = _out_1
    x = chebpts(ml.ml_add(n, 3), ml.ml_horzcat(a, b))
    x = ml.ml_get(x, ml.ml_colon(2, ml.ml_sub(ml.ml_end(x, 0, 1), 1)))
    p_interp = chebfun.interp1(x, ml.feval(f, x), ml.ml_horzcat(a, b))
    r = ml.roots(ml.ml_sub(f, p_interp))
    if ml.ml_bool(ml.ml_eq(ml.numel(r), ml.numel(x))):
        p = p_interp
    else:
        r = ml.roots(ml.ml_sub(f, p_interp))
        sums = ml.ml_mtimes(ml.sign(ml.feval(ml.ml_sub(f, p_interp), a)), intpsign(n, r, ml.ml_horzcat(a, b)))
        sumshistory = ml.norm(sums, ml.inf)
        itwatson = 100
        for ii in ml.ml_iter(ml.ml_colon(1, itwatson)):
            r = ml.roots(ml.ml_sub(f, p_interp))
            g = ml.ml_mtimes(ml.sign(ml.feval(ml.ml_sub(f, p_interp), a)), intpsign(n, r, ml.ml_horzcat(a, b)))
            A = clenshaw_vec_chebU(ml.ml_sub(ml.ml_mrdivide(ml.ml_mtimes(2, ml.ml_sub(r, a)), ml.ml_sub(b, a)), 1), ml.eye(ml.ml_add(n, 1)))
            dfp = ml.diff(ml.ml_sub(f, p_interp))
            D = ml.diag(ml.ml_rdivide(2, ml.abs(ml.feval(dfp, r))))
            H = ml.ml_mtimes(ml.ml_mtimes(ml.ml_ctranspose(A), D), A)
            dc = ml.ml_mldivide(H, ml.ml_ctranspose(g))
            dp = chebfun(ultra2ultra(dc, 1, 0), ml.ml_horzcat(a, b), 'coeffs')
            gam = 1
            pnow = p_interp
            while ml.ml_bool(ml.ml_gt(gam, 1e-5)):
                p_interp = ml.ml_add(pnow, ml.ml_mtimes(gam, dp))
                r = ml.roots(ml.ml_sub(f, p_interp))
                sums = intpsign(n, r, ml.ml_horzcat(a, b))
                if ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.norm(sums, ml.inf), sumshistory)) and ml.ml_bool(ml.ml_ge(ml.length(r), ml.ml_add(n, 1))))):
                    break
                gam = ml.ml_mrdivide(gam, 2)
            sumshistory = ml.norm(sums, ml.inf)
            if ml.ml_bool(ml.ml_lt(sumshistory, ml.ml_mrdivide(tol, ml.ml_sub(b, a)))):
                break
        if ml.ml_bool(ml.ml_eq(ii, itwatson)):
            ml.warning('CHEBFUN:POLYFIT:MAXITER', 'The maximum number of iterations was reach. Answer may not be accurate.')
        p = p_interp
    return p

def intpsign(n: Any = _UNSET, r: Any = _UNSET, dom: Any = _UNSET) -> Any:
    sums = ml.ml_empty()
    a = ml.ml_get(dom, 1)
    b = ml.ml_get(dom, 2)
    _out_0, _out_1 = ml.ml_call_nargout(2, legpts, n, ml.ml_horzcat(a, ml.ml_get(r, 1)))
    x = _out_0
    w = _out_1
    xnew = ml.ml_sub(ml.ml_mrdivide(ml.ml_mtimes(2, ml.ml_sub(x, a)), ml.ml_sub(b, a)), 1)
    sums = ml.ml_mtimes(w, clenshaw_vec_chebU(xnew, ml.eye(ml.ml_add(n, 1))))
    for jj in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(ml.length(r), 1))):
        _out_0, _out_1 = ml.ml_call_nargout(2, legpts, n, ml.ml_horzcat(ml.ml_get(r, jj), ml.ml_get(r, ml.ml_add(jj, 1))))
        x = _out_0
        w = _out_1
        xnew = ml.ml_sub(ml.ml_mrdivide(ml.ml_mtimes(2, ml.ml_sub(x, a)), ml.ml_sub(b, a)), 1)
        sums = ml.ml_add(sums, ml.ml_mtimes(ml.ml_mpower(ml.ml_neg(1), jj), ml.ml_mtimes(w, clenshaw_vec_chebU(xnew, ml.eye(ml.ml_add(n, 1))))))
    if ml.ml_bool(ml.ml_gt(ml.length(r), 1)):
        jj = ml.ml_add(jj, 1)
        _out_0, _out_1 = ml.ml_call_nargout(2, legpts, n, ml.ml_horzcat(ml.ml_get(r, jj), b))
        x = _out_0
        w = _out_1
        xnew = ml.ml_sub(ml.ml_mrdivide(ml.ml_mtimes(2, ml.ml_sub(x, a)), ml.ml_sub(b, a)), 1)
        sums = ml.ml_add(sums, ml.ml_mtimes(ml.ml_mpower(ml.ml_neg(1), jj), ml.ml_mtimes(w, clenshaw_vec_chebU(xnew, ml.eye(ml.ml_add(n, 1))))))
    return sums

def clenshaw_vec_chebU(x: Any = _UNSET, c: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    x = ml.repmat(ml.ml_get(x, ml.ML_COLON), 1, ml.size(c, 2))
    bk1 = ml.zeros(ml.size(x, 1), ml.size(c, 2))
    bk2 = bk1
    e = ml.ones(ml.size(x, 1), 1)
    x = ml.ml_mtimes(2, x)
    n = ml.ml_sub(ml.size(c, 1), 1)
    for k in ml.ml_iter(ml.ml_colon(ml.ml_add(n, 1), 3, ml.ml_neg(2))):
        bk2 = ml.ml_sub(ml.ml_add(ml.ml_mtimes(e, ml.ml_get(c, k, ml.ML_COLON)), ml.ml_times(x, bk1)), bk2)
        bk1 = ml.ml_sub(ml.ml_add(ml.ml_mtimes(e, ml.ml_get(c, ml.ml_sub(k, 1), ml.ML_COLON)), ml.ml_times(x, bk2)), bk1)
    if ml.ml_bool(ml.mod(n, 2)):
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.deal, ml.ml_sub(ml.ml_add(ml.ml_mtimes(e, ml.ml_get(c, 2, ml.ML_COLON)), ml.ml_times(x, bk1)), bk2), bk1)
        bk1 = _out_0
        bk2 = _out_1
    y = ml.ml_sub(ml.ml_add(ml.ml_mtimes(e, ml.ml_get(c, 1, ml.ML_COLON)), ml.ml_times(x, bk1)), bk2)
    return y
