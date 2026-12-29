"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/pswfpts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
legpts = LazySymbol('chebfun_target.translated.legpts', 'legpts')
pswf = LazySymbol('chebfun_target.translated.pswf', 'pswf')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def pswfpts(N: Any = _UNSET, c: Any = _UNSET, dom: Any = _UNSET, quadtype: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (N, c, dom, quadtype) if _a is not _UNSET])
        x = ml.ml_empty()
        w = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            dom = ml.ml_horzcat(ml.ml_neg(1), 1)
            quadtype = 'roots'
        if ml.ml_bool(ml.ml_eq(_nargin, 3)):
            if ml.ml_bool(ml.isnumeric(dom)):
                quadtype = 'roots'
            else:
                quadtype = dom
                dom = ml.ml_horzcat(ml.ml_neg(1), 1)
        ml.assert_(ml.ml_ge(_nargin, 2), 'PSWFPTS requires at least two input arguments.')
        ml.assert_((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(N), 1)) and ml.ml_bool(ml.ml_eq(ml.round(N), N)))) and ml.ml_bool(ml.ml_ge(N, 0))), 'Input N must be a non-negative integer.')
        ml.assert_((ml.ml_bool(ml.ml_eq(ml.numel(c), 1)) and ml.ml_bool(ml.ml_gt(c, 0))), 'Input C must be a non-negative scalar.')
        ml.assert_((ml.ml_bool(ml.ml_eq(ml.numel(dom), 2)) and ml.ml_bool(ml.all(ml.isfinite(dom)))), 'Domain must be a finite two-vector.')
        if ml.ml_bool(ml.ml_eq(N, 0)):
            x = ml.ml_empty()
            w = ml.ml_empty()
            return ml.ml_return_n(_nargout, x, w)
        if ml.ml_bool(ml.strcmpi(quadtype, 'ggq')):
            _out_0, _out_1 = ml.ml_call_nargout(2, pswfggq, N, c)
            x = _out_0
            w = _out_1
        else:
            _out_0, _out_1 = ml.ml_call_nargout(2, pswfrootsquad, N, c)
            x = _out_0
            w = _out_1
        x = ml.mean(ml.ml_horzcat(x, ml.ml_neg(ml.flipud(x))), 2)
        w = ml.mean(ml.ml_vertcat(w, ml.fliplr(w)))
        if ml.ml_bool(ml.ml_ge(_nargin, 3)):
            x = scaleNodes(x, dom)
            w = scaleWeights(w, dom)
        return ml.ml_return_n(_nargout, x, w)

def pswfrootsquad(N: Any = _UNSET, c: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        w = ml.ml_empty()
        V = pswf(ml.ml_colon(0, N), c, ml.ml_horzcat(ml.ml_neg(1), 1), 'coeffs')
        x = legroots(ml.ml_get(V, ml.ML_COLON, ml.ml_end(V, 1, 2)))
        if ml.ml_bool(ml.ml_gt(_nargout, 1)):
            S = ml.ml_mtimes(2, ml.ml_get(V, 1, ml.ml_colon(1, N)))
            P = legpolyval(ml.ml_get(V, ml.ML_COLON, ml.ml_colon(1, N)), x)
            w = ml.ml_mrdivide(S, P)
        return ml.ml_return_n(_nargout, x, w)

def pswfggq(N: Any = _UNSET, c: Any = _UNSET, x: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (N, c, x) if _a is not _UNSET])
        w = ml.ml_empty()
        A = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 2)):
            x = legpts(N)
            a = 0.5
            x = ml.ml_rdivide(ml.asin(ml.ml_mtimes(a, x)), ml.asin(a))
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 2)) and ml.ml_bool(ml.ml_gt(c, N)))):
            for cc in ml.ml_iter(ml.ml_horzcat(ml.ml_colon(N, c, 2), c)):
                _out_0, _out_1 = ml.ml_call_nargout(2, pswfggq, N, cc, x)
                x = _out_0
                w = _out_1
            return ml.ml_return_n(_nargout, x, w)
        V = pswf(ml.ml_colon(0, ml.ml_sub(ml.ml_mtimes(2, N), 1)), c, ml.ml_horzcat(ml.ml_neg(1), 1), 'coeffs')
        S = ml.ml_mtimes(2, ml.ml_get(V, 1, ml.ML_COLON))
        M = ml.size(V, 1)
        C = ultraS.convertmat(ml.ml_sub(M, 1), 0.5, 0.5)
        Vp = ml.ml_mldivide(C, ml.ml_get(V, ml.ml_colon(2, ml.ml_end(V, 0, 2)), ml.ML_COLON))
        A = ml.zeros(ml.ml_mtimes(2, N), ml.ml_mtimes(2, N))
        for k in ml.ml_iter(ml.ml_colon(1, 10)):
            A = ml.ml_set_cow(A, legpolyval(V, x), ml.ml_colon(1, ml.ml_end(A, 0, 2), 2), ml.ML_COLON)
            A = ml.ml_set_cow(A, legpolyval(Vp, x), ml.ml_colon(2, ml.ml_end(A, 0, 2), 2), ml.ML_COLON)
            w = ml.ml_mrdivide(S, A)
            dx = ml.ml_rdivide(ml.ml_get(w, ml.ml_colon(2, ml.ml_end(w, 0, 1), 2)), ml.ml_get(w, ml.ml_colon(1, ml.ml_end(w, 0, 1), 2)))
            x = ml.ml_add(x, ml.ml_transpose(dx))
            if ml.ml_bool(ml.ml_lt(ml.norm(dx, ml.inf), 1e-12)):
                break
        if ml.ml_bool((ml.ml_bool(ml.any(ml.isnan(x))) or ml.ml_bool(ml.any(ml.ml_gt(ml.abs(x), 1))))):
            ml.error('CHEBFUN:pswfpts:iterationfailure', 'Newton iteration failed to converge.')
        elif ml.ml_bool(ml.ml_gt(ml.norm(dx, ml.inf), 1e-10)):
            ml.warning('CHEBFUN:pswfpts:possibleiterationfailure', 'Newton iteration may have failed to converge.')
        w = ml.ml_mrdivide(S, legpolyval(V, x))
        return ml.ml_return_n(_nargout, x, w)

def legroots(v: Any = _UNSET) -> Any:
    x = ml.ml_empty()
    B = ml.ml_empty()
    C = ml.ml_empty()
    v = ml.ml_get(v, ml.ml_colon(1, ml.find(v, 1, 'last')))
    n = ml.ml_sub(ml.length(v), 1)
    N = ml.ml_colon(0, n)
    a = ml.ml_rdivide(ml.ml_add(N, 1), ml.ml_add(ml.ml_mtimes(2, N), 1))
    g = ml.ml_rdivide(N, ml.ml_add(ml.ml_mtimes(2, N), 1))
    C = ml.ml_add(ml.diag(ml.ml_get(a, ml.ml_colon(1, ml.ml_sub(n, 1))), 1), ml.diag(ml.ml_get(g, ml.ml_colon(2, n)), ml.ml_neg(1)))
    C = ml.ml_set_cow(C, ml.ml_neg(ml.ml_ctranspose(ml.ml_get(v, ml.ml_colon(1, n)))), ml.ml_end(C, 0, 2), ml.ML_COLON)
    D = ml.ml_add(ml.ml_neg(ml.ml_get(v, ml.ml_sub(n, 1))), ml.ml_mtimes(ml.ml_sub(1, ml.ml_mrdivide(1, n)), ml.ml_get(v, ml.ml_add(n, 1))))
    C = ml.ml_set_cow(C, D, ml.ml_end(C, 0, 2), ml.ml_sub(ml.ml_end(C, 1, 2), 1))
    B = ml.eye(n)
    B = ml.ml_set_cow(B, ml.ml_mtimes(ml.ml_sub(2, ml.ml_mrdivide(1, n)), ml.ml_get(v, ml.ml_add(n, 1))), n, n)
    x = ml.eig(C, B)
    x = ml.ml_set_cow(x, ml.ml_empty(), ml.ml_gt(ml.abs(ml.imag(x)), 1e-13))
    x = ml.ml_set_cow(x, ml.ml_empty(), ml.ml_gt(ml.abs(x), 1))
    x = ml.sort(x)
    return x

def legpolyval(c: Any = _UNSET, x: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    x = ml.repmat(ml.ml_get(x, ml.ML_COLON), 1, ml.size(c, 2))
    bk1 = ml.zeros(ml.size(x, 1), ml.size(c, 2))
    bk2 = bk1
    e = ml.ones(ml.size(x, 1), 1)
    n = ml.ml_sub(ml.size(c, 1), 1)
    for k in ml.ml_iter(ml.ml_colon(n, 1, ml.ml_neg(1))):
        bk = ml.ml_sub(ml.ml_add(ml.ml_mtimes(e, ml.ml_get(c, ml.ml_add(k, 1), ml.ML_COLON)), ml.ml_times(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_add(ml.ml_mtimes(2, k), 1), ml.ml_add(k, 1)), x), bk1)), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_add(k, 1), ml.ml_add(k, 2)), bk2))
        bk2 = bk1
        bk1 = bk
    y = ml.ml_sub(ml.ml_add(ml.ml_mtimes(e, ml.ml_get(c, 1, ml.ML_COLON)), ml.ml_times(x, bk1)), ml.ml_mtimes(0.5, bk2))
    return y

def scaleNodes(x: Any = _UNSET, dom: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.ml_get(dom, 1), ml.ml_neg(1))) and ml.ml_bool(ml.ml_eq(ml.ml_get(dom, 2), 1)))):
        y = x
        return y
    y = ml.ml_add(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_get(dom, 2), ml.ml_add(x, 1)), 2), ml.ml_mrdivide(ml.ml_mtimes(ml.ml_get(dom, 1), ml.ml_sub(1, x)), 2))
    return y

def scaleWeights(w: Any = _UNSET, dom: Any = _UNSET) -> Any:
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.ml_get(dom, 1), ml.ml_neg(1))) and ml.ml_bool(ml.ml_eq(ml.ml_get(dom, 2), 1)))):
        return w
    w = ml.ml_mtimes(ml.ml_mrdivide(ml.diff(dom), 2), w)
    return w
