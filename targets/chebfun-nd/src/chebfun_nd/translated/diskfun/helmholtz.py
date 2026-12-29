"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/helmholtz.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def helmholtz(f: Any = _UNSET, K: Any = _UNSET, bc: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, K, bc, m, n) if _a is not _UNSET])
    u = ml.ml_empty()
    CFS = ml.ml_empty()
    kB = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 5)):
        n = m
    m = ml.ml_add(ml.ml_mtimes(2, m), 1)
    if ml.ml_bool(ml.ml_eq(ml.mod(n, 2), 1)):
        ml.error('DISKFUN:HELMHOLTZ:N', 'The Fourier discretization size must be even.')
    D1 = ultraS.diffmat(m, 1)
    D2 = ultraS.diffmat(m, 2)
    Mr = ultraS.multmat(m, ml.ml_vertcat(0, 1), 1)
    Mr2 = ultraS.multmat(m, ml.ml_vertcat(0.5, 0, 0.5), 2)
    Mr2c = ultraS.multmat(m, ml.ml_vertcat(0.5, 0, 0.5), 0)
    S1 = ultraS.convertmat(m, 0, 1)
    S12 = ultraS.convertmat(m, 1, 1)
    x0 = chebpts(m)
    th0 = ml.ml_mtimes(ml.pi, trigpts(n))
    if ml.ml_bool(ml.isa(f, 'function_handle')):
        f = (lambda f=f: ml.ml_anon((lambda r, th: ml.feval(f, th, r)), '@(r,th)feval(f,th,r)'))()
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x0, th0)
        rhs_r = _out_0
        rhs_theta = _out_1
        F = ml.ml_times(ml.ml_power(rhs_r, 2), ml.feval(f, rhs_r, rhs_theta))
        realValued = ml.isreal(F)
        F = ml.ml_transpose(ml.ml_mtimes(S1, chebtech2.vals2coeffs(ml.ml_transpose(F))))
        F = trigtech.vals2coeffs(F)
    elif ml.ml_bool(ml.isa(f, 'diskfun')):
        realValued = 1
        F = ml.ml_dispatch('coeffs2', f, n, m)
        F = ml.ml_mtimes(ml.ml_mtimes(S1, Mr2c), F)
        F = ml.ml_transpose(F)
    elif ml.ml_bool(ml.isa(f, 'double')):
        realValued = 0
        f = chebtech2.alias(ml.ml_transpose(trigtech.alias(ml.ml_transpose(f), n)), m)
        F = ml.ml_mtimes(ml.ml_mtimes(S1, Mr2c), f)
        F = ml.ml_transpose(F)
    d = ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_neg(n), 2), realValued), n), realValued)
    L = ml.ml_add(ml.ml_add(ml.ml_mtimes(Mr2, D2), ml.ml_mtimes(ml.ml_mtimes(S12, Mr), D1)), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mpower(K, 2), S1), Mr2c))
    L = ml.ml_get(L, ml.ml_colon(1, ml.ml_sub(ml.ml_end(L, 0, 2), 2)), ml.ML_COLON)
    bcvals = ml.feval(bc, th0)
    bc = trigtech.vals2coeffs(bcvals)
    S1 = ml.ml_get(S1, ml.ml_colon(1, ml.ml_sub(ml.ml_end(S1, 0, 2), 2)), ml.ML_COLON)
    W = ml.ml_vertcat(1, ml.zeros(ml.ml_mrdivide(ml.ml_sub(m, 1), 2), 1))
    CFS = ml.zeros(m, n)
    for k in ml.ml_iter(ml.ml_colon(1, d)):
        j = ml.ml_sub(ml.ml_add(ml.ml_mrdivide(ml.ml_neg(n), 2), k), 1)
        a = ml.ml_add(ml.mod(j, 2), 1)
        B = ml.ml_sub(L, ml.ml_mtimes(ml.ml_mpower(j, 2), S1))
        kB = ml.ml_vertcat(ml.zeros(1, ml.ml_add(ml.ml_mrdivide(ml.ml_sub(m, 1), 2), ml.abs(ml.ml_sub(ml.mod(j, 2), 1)))), ml.ml_get(B, ml.ml_colon(a, ml.ml_end(B, 0, 2), 2), ml.ml_colon(a, ml.ml_end(B, 1, 2), 2)))
        kB = ml.ml_set_cow(kB, 1, 1, 1)
        w = ml.ml_get(W, ml.ml_colon(1, ml.ml_sub(ml.ml_end(W, 0, 1), ml.ml_sub(a, 1))))
        b = ml.ml_vertcat(ml.ml_get(bc, k), ml.ml_transpose(ml.ml_get(F, k, ml.ml_colon(a, ml.ml_sub(ml.ml_end(F, 1, 2), 2), 2))))
        invBb = ml.ml_mldivide(kB, b)
        invBw = ml.ml_mldivide(kB, w)
        CFS = ml.ml_set_cow(CFS, ml.ml_sub(invBb, ml.ml_mrdivide(ml.ml_mtimes(ml.sum(ml.ml_get(invBb, ml.ml_colon(2, ml.ml_end(invBb, 0, 1)))), invBw), ml.ml_add(1, ml.sum(ml.ml_get(invBw, ml.ml_colon(2, ml.ml_end(invBw, 0, 1))))))), ml.ml_colon(a, ml.ml_end(CFS, 0, 2), 2), k)
    if ml.ml_bool(ml.ml_eq(realValued, 1)):
        CFS = ml.ml_set_cow(CFS, ml.fliplr(ml.conj(ml.ml_get(CFS, ml.ML_COLON, ml.ml_colon(2, ml.ml_sub(d, 1))))), ml.ML_COLON, ml.ml_colon(ml.ml_add(d, 1), n))
    u = diskfun.coeffs2diskfun(CFS)
    return u
