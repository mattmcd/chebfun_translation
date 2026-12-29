"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/dlt.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
leg2cheb = LazySymbol('chebfun_target.translated.leg2cheb', 'leg2cheb')
legpts = LazySymbol('chebfun_target.translated.legpts', 'legpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def dlt(c: Any = _UNSET) -> Any:
    v = ml.ml_empty()
    N = ml.size(c, 1)
    if ml.ml_bool(ml.ml_eq(N, 0)):
        v = c
    elif ml.ml_bool(ml.ml_lt(N, 5000)):
        v = dlt_direct(c)
    else:
        c_cheb = leg2cheb(c)
        v = ndct_legpts(c_cheb)
    return v

def dlt_direct(c: Any = _UNSET) -> Any:
    v = ml.ml_empty()
    N = ml.size(c, 1)
    if ml.ml_bool(ml.ml_eq(N, 1)):
        v = ml.ml_add(1, ml.ml_mtimes(0, c))
        return v
    x = legpts(N)
    v = ml.ml_add(ml.repmat(ml.ml_get(c, 1, ml.ML_COLON), ml.length(x), 1), ml.bsxfun(ml.ml_times, ml.ml_get(c, 2, ml.ML_COLON), x))
    Pm1 = ml.ml_add(1, ml.ml_mtimes(0, x))
    P = x
    for n in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(N, 2))):
        Pp1 = ml.ml_sub(ml.ml_mtimes(ml.ml_sub(2, ml.ml_mrdivide(1, ml.ml_add(n, 1))), ml.ml_times(P, x)), ml.ml_mtimes(ml.ml_sub(1, ml.ml_mrdivide(1, ml.ml_add(n, 1))), Pm1))
        Pm1 = P
        P = Pp1
        v = ml.ml_add(v, ml.bsxfun(ml.ml_times, ml.ml_get(c, ml.ml_add(n, 2), ml.ML_COLON), P))
    return v

def ndct_legpts(c: Any = _UNSET) -> Any:
    v = ml.ml_empty()
    dt = ml.ml_empty()
    tol = ml.eps
    L = 18
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, c)
    n = _out_0
    m = _out_1
    nn = ml.ml_transpose(ml.ml_colon(0, ml.ml_sub(n, 1)))
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, legpts, n)
    t_leg = _out_3
    t_leg = ml.ml_get(t_leg, ml.ml_colon(ml.ml_end(t_leg, 0, 1), 1, ml.ml_neg(1)))
    t_cheb = ml.ml_rdivide(ml.ml_mtimes(ml.ml_add(ml.ml_transpose(ml.ml_colon(0, ml.ml_sub(n, 1))), 0.5), ml.pi), n)
    dt = ml.ml_sub(t_leg, t_cheb)
    dt = ml.ml_set_cow(dt, ml.ml_neg(ml.ml_get(dt, ml.ml_colon(1, ml.ceil(ml.ml_mrdivide(n, 2))))), ml.ml_colon(n, ml.ceil(ml.ml_mrdivide(ml.ml_add(n, 1), 2)), ml.ml_neg(1)))
    dt = ml.repmat(dt, 1, m)
    nn = ml.repmat(nn, 1, m)
    Dt = 1
    scl = 1
    v = dct3_scaled(c)
    for l in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(L, 1))):
        c = ml.ml_times(nn, c)
        Dt = ml.ml_times(Dt, dt)
        scl = ml.ml_mtimes(scl, l)
        sgn = ml.ml_mpower(ml.ml_neg(1), ml.floor(ml.ml_mrdivide(ml.ml_add(l, 1), 2)))
        if ml.ml_bool(ml.mod(l, 2)):
            dv = ml.ml_times(ml.ml_mtimes(ml.ml_mrdivide(sgn, scl), Dt), dst3_shifted(c))
        else:
            dv = ml.ml_times(ml.ml_mtimes(ml.ml_mrdivide(sgn, scl), Dt), dct3_scaled(c))
        v = ml.ml_add(v, dv)
        if ml.ml_bool(ml.ml_lt(ml.norm(dv, ml.inf), tol)):
            break
    v = ml.ml_get(v, ml.ml_colon(ml.ml_end(v, 0, 2), 1, ml.ml_neg(1)), ml.ML_COLON)
    if ml.ml_bool(ml.isreal(c)):
        v = ml.real(v)
    elif ml.ml_bool(ml.isreal(ml.ml_mtimes(1j, c))):
        v = ml.imag(v)
    return v

def dct3_scaled(c: Any = _UNSET) -> Any:
    if c is not _UNSET:
        c = ml.ml_copy(c)
    v = ml.ml_empty()
    c = ml.ml_set_cow(c, ml.ml_mtimes(2, ml.ml_get(c, 1, ml.ML_COLON)), 1, ml.ML_COLON)
    v = chebfun.dct(c, 3)
    return v

def dst3_shifted(c: Any = _UNSET) -> Any:
    v = ml.ml_empty()
    c = ml.ml_vertcat(ml.ml_get(c, ml.ml_colon(2, ml.ml_end(c, 0, 2)), ml.ML_COLON), ml.zeros(1, ml.size(c, 2)))
    v = chebfun.dst(c, 3)
    return v
