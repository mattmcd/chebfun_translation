"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/idlt.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
leg2cheb = LazySymbol('chebfun_target.translated.leg2cheb', 'leg2cheb')
legpts = LazySymbol('chebfun_target.translated.legpts', 'legpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def idlt(f: Any = _UNSET) -> Any:
    c = ml.ml_empty()
    N = ml.size(f, 1)
    if ml.ml_bool(ml.ml_eq(N, 0)):
        c = f
    elif ml.ml_bool(ml.ml_lt(N, 5000)):
        c = idlt_direct(f)
    else:
        n = ml.size(f, 1)
        _out_0, _out_1 = ml.ml_call_nargout(2, legpts, n)
        w = _out_1
        wf = ml.bsxfun(ml.ml_times, ml.ml_transpose(w), f)
        c = ndct_transpose(wf)
        c = leg2cheb(c, 'transpose')
        c = ml.bsxfun(ml.ml_times, ml.ml_add(ml.ml_transpose(ml.ml_colon(0, ml.ml_sub(n, 1))), 0.5), c)
    return c

def idlt_direct(c: Any = _UNSET) -> Any:
    v = ml.ml_empty()
    N = ml.size(c, 1)
    if ml.ml_bool(ml.ml_eq(N, 1)):
        v = ml.ml_add(1, ml.ml_mtimes(0, c))
        return v
    _out_0, _out_1 = ml.ml_call_nargout(2, legpts, N)
    x = _out_0
    w = _out_1
    c = ml.bsxfun(ml.ml_times, ml.ml_transpose(w), c)
    Pm1 = ml.ml_add(1, ml.ml_mtimes(0, x))
    P = x
    v = ml.zeros(ml.size(c))
    v = ml.ml_set_cow(v, ml.sum(c, 1), 1, ml.ML_COLON)
    v = ml.ml_set_cow(v, ml.ml_mtimes(ml.ml_transpose(x), c), 2, ml.ML_COLON)
    for n in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(N, 2))):
        Pp1 = ml.ml_sub(ml.ml_mtimes(ml.ml_sub(2, ml.ml_mrdivide(1, ml.ml_add(n, 1))), ml.ml_times(P, x)), ml.ml_mtimes(ml.ml_sub(1, ml.ml_mrdivide(1, ml.ml_add(n, 1))), Pm1))
        Pm1 = P
        P = Pp1
        v = ml.ml_set_cow(v, ml.ml_mtimes(ml.ml_transpose(P), c), ml.ml_add(n, 2), ml.ML_COLON)
    v = ml.bsxfun(ml.ml_times, ml.ml_add(ml.ml_transpose(ml.ml_colon(0, ml.ml_sub(N, 1))), 0.5), v)
    return v

def ndct_transpose(f: Any = _UNSET) -> Any:
    c = ml.ml_empty()
    dt = ml.ml_empty()
    tol = ml.eps
    L = 18
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, f)
    n = _out_0
    m = _out_1
    nn = ml.ml_transpose(ml.ml_colon(0, ml.ml_sub(n, 1)))
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, legpts, n)
    t_leg = _out_3
    t_leg = ml.ml_get(t_leg, ml.ml_colon(ml.ml_end(t_leg, 0, 1), 1, ml.ml_neg(1)))
    f = ml.ml_get(f, ml.ml_colon(ml.ml_end(f, 0, 2), 1, ml.ml_neg(1)), ml.ML_COLON)
    t_cheb = ml.ml_rdivide(ml.ml_mtimes(ml.ml_add(ml.ml_transpose(ml.ml_colon(0, ml.ml_sub(n, 1))), 0.5), ml.pi), n)
    dt = ml.ml_sub(t_leg, t_cheb)
    dt = ml.ml_set_cow(dt, ml.ml_neg(ml.ml_get(dt, ml.ml_colon(1, ml.ceil(ml.ml_mrdivide(n, 2))))), ml.ml_colon(n, ml.ceil(ml.ml_mrdivide(ml.ml_add(n, 1), 2)), ml.ml_neg(1)))
    dt = ml.repmat(dt, 1, m)
    nn = ml.repmat(nn, 1, m)
    NN = 1
    scl = 1
    sgn = ml.ml_neg(1)
    c = chebfun.dct(f, 2)
    for l in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(L, 1))):
        f = ml.ml_times(dt, f)
        NN = ml.ml_times(nn, NN)
        scl = ml.ml_mtimes(scl, l)
        if ml.ml_bool(ml.mod(l, 2)):
            dc = ml.ml_times(ml.ml_mtimes(ml.ml_mrdivide(sgn, scl), NN), dst3_shifted_transpose(f))
        else:
            dc = ml.ml_times(ml.ml_mtimes(ml.ml_mrdivide(sgn, scl), NN), chebfun.dct(f, 2))
        if ml.ml_bool(ml.ml_eq(ml.ml_mrdivide(l, 2), ml.round(ml.ml_mrdivide(l, 2)))):
            sgn = ml.ml_neg(sgn)
        c = ml.ml_add(c, dc)
        if ml.ml_bool(ml.ml_lt(ml.norm(dc, ml.inf), tol)):
            break
    if ml.ml_bool(ml.isreal(f)):
        c = ml.real(c)
    elif ml.ml_bool(ml.isreal(ml.ml_mtimes(1j, f))):
        c = ml.imag(c)
    return c

def dst3_shifted_transpose(c: Any = _UNSET) -> Any:
    v = ml.ml_empty()
    v = chebfun.dst(c, 2)
    v = ml.ml_vertcat(ml.zeros(1, ml.size(c, 2)), ml.ml_get(v, ml.ml_colon(1, ml.ml_sub(ml.ml_end(v, 0, 2), 1)), ml.ML_COLON))
    return v
