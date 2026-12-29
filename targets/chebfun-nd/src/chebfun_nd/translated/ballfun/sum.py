"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/sum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
trigspec = LazySymbol('chebfun_target.translated.trigspec._class', 'trigspec')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sum(f: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dim) if _a is not _UNSET])
    g = ml.ml_empty()
    C = ml.ml_empty()
    K = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        dim = 1
    if ml.ml_bool(ml.isempty(f)):
        if ml.ml_bool(ml.ml_eq(dim, 1)):
            g = spherefun()
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(dim, 2)) or ml.ml_bool(ml.ml_eq(dim, 3)))):
            g = diskfun()
        else:
            ml.error('BALLFUN:sum: Input arguments not supported')
        return g
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, f)
    m = _out_0
    n = _out_1
    p = _out_2
    m = ml.ml_add(m, 2)
    p = ml.ml_add(p, 2)
    F = ml.ml_dispatch('coeffs3', f, m, n, p)
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        Mr2 = ultraS.multmat(m, ml.ml_vertcat(0.5, 0, 0.5), 0)
        F = ml.reshape(ml.ml_mtimes(Mr2, ml.reshape(F, m, ml.ml_empty())), m, n, p)
        K = ml.zeros(1, m)
        for i in ml.ml_iter(ml.ml_colon(0, ml.ml_sub(m, 1))):
            if ml.ml_bool(ml.ml_eq(ml.mod(i, 4), 0)):
                K = ml.ml_set_cow(K, ml.ml_mrdivide(ml.ml_neg(1), ml.ml_sub(ml.ml_mpower(i, 2), 1)), ml.ml_add(i, 1))
            elif ml.ml_bool(ml.ml_eq(ml.mod(i, 4), 1)):
                K = ml.ml_set_cow(K, ml.ml_mrdivide(1, ml.ml_add(i, 1)), ml.ml_add(i, 1))
            elif ml.ml_bool(ml.ml_eq(ml.mod(i, 4), 2)):
                K = ml.ml_set_cow(K, ml.ml_mrdivide(ml.ml_neg(1), ml.ml_sub(ml.ml_mpower(i, 2), 1)), ml.ml_add(i, 1))
            else:
                K = ml.ml_set_cow(K, ml.ml_mrdivide(ml.ml_neg(1), ml.ml_sub(i, 1)), ml.ml_add(i, 1))
        A = ml.zeros(n, p)
        for i in ml.ml_iter(ml.ml_colon(1, m)):
            A = ml.ml_add(A, ml.ml_times(ml.ml_get(K, i), ml.reshape(ml.ml_get(F, i, ml.ML_COLON, ml.ML_COLON), n, p)))
        g = spherefun.coeffs2spherefun(ml.ml_transpose(A))
    elif ml.ml_bool(ml.ml_eq(dim, 2)):
        Listp = ml.ml_sub(ml.ml_sub(ml.ml_colon(1, n), ml.floor(ml.ml_mrdivide(n, 2))), 1)
        C = ml.ml_rdivide(ml.ml_mtimes(ml.ml_neg(1j), ml.ml_sub(ml.ml_power(ml.ml_neg(1), Listp), 1)), Listp)
        C = ml.ml_set_cow(C, ml.ml_mtimes(2, ml.pi), ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1))
        A = ml.zeros(m, p)
        for i in ml.ml_iter(ml.ml_colon(1, n)):
            A = ml.ml_add(A, ml.ml_mtimes(ml.ml_get(C, i), ml.reshape(ml.ml_get(F, ml.ML_COLON, i, ml.ML_COLON), m, p)))
        g = diskfun.coeffs2diskfun(ml.real(A))
    elif ml.ml_bool(ml.ml_eq(dim, 3)):
        Msin = trigspec.multmat(p, ml.ml_vertcat(.5j, 0, ml.ml_neg(.5j)))
        F = ml.reshape(ml.ml_mtimes(ml.reshape(F, ml.ml_empty(), p), ml.ml_transpose(Msin)), m, n, p)
        Listp = ml.ml_sub(ml.ml_sub(ml.ml_colon(1, p), ml.floor(ml.ml_mrdivide(p, 2))), 1)
        C = ml.ml_rdivide(ml.ml_mtimes(ml.ml_neg(1j), ml.ml_sub(ml.ml_power(ml.ml_neg(1), Listp), 1)), Listp)
        C = ml.ml_set_cow(C, ml.pi, ml.ml_add(ml.floor(ml.ml_mrdivide(p, 2)), 1))
        A = ml.zeros(m, n)
        for i in ml.ml_iter(ml.ml_colon(1, p)):
            A = ml.ml_add(A, ml.ml_mtimes(ml.ml_get(C, i), ml.ml_get(F, ml.ML_COLON, ml.ML_COLON, i)))
        g = diskfun.coeffs2diskfun(ml.real(A))
    else:
        ml.error('BALLFUN:sum: Input arguments not supported')
    return g
