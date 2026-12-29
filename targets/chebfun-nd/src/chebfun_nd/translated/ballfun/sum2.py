"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/sum2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
trigspec = LazySymbol('chebfun_target.translated.trigspec._class', 'trigspec')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sum2(f: Any = _UNSET, dims: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dims) if _a is not _UNSET])
    ff = ml.ml_empty()
    A = ml.ml_empty()
    C = ml.ml_empty()
    IntChebyshev = ml.ml_empty()
    IntTheta = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        ff = chebfun()
        return ff
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        dims = ml.ml_horzcat(2, 3)
    dims = ml.sort(dims)
    dim_1 = ml.ml_get(dims, 1)
    dim_2 = ml.ml_get(dims, 2)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, f)
    m = _out_0
    n = _out_1
    p = _out_2
    m = ml.ml_add(m, 2)
    p = ml.ml_add(p, 2)
    F = ml.ml_dispatch('coeffs3', f, m, n, p)
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(dim_1, 2)) and ml.ml_bool(ml.ml_eq(dim_2, 3)))):
        F = ml.reshape(ml.ml_get(F, ml.ML_COLON, ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1), ml.ML_COLON), m, p)
        Msin = trigspec.multmat(p, ml.ml_vertcat(.5j, 0, ml.ml_neg(.5j)))
        F = ml.ml_mtimes(F, ml.ml_transpose(Msin))
        Listp = ml.ml_sub(ml.ml_sub(ml.ml_colon(1, p), ml.floor(ml.ml_mrdivide(p, 2))), 1)
        C = ml.ml_rdivide(ml.ml_mtimes(ml.ml_neg(1j), ml.ml_sub(ml.ml_power(ml.ml_neg(1), Listp), 1)), Listp)
        C = ml.ml_set_cow(C, ml.pi, ml.ml_add(ml.floor(ml.ml_mrdivide(p, 2)), 1))
        C = ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), ml.ml_transpose(C))
        A = ml.ml_mtimes(F, C)
        ff = chebfun(A, 'coeffs')
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(dim_1, 1)) and ml.ml_bool(ml.ml_eq(dim_2, 2)))):
        Mr2 = ultraS.multmat(m, ml.ml_vertcat(0.5, 0, 0.5), 0)
        F = ml.reshape(ml.ml_mtimes(Mr2, ml.reshape(F, m, ml.ml_empty())), m, n, p)
        IntChebyshev = ml.zeros(1, m)
        for i in ml.ml_iter(ml.ml_colon(0, ml.ml_sub(m, 1))):
            if ml.ml_bool(ml.ml_eq(ml.mod(i, 4), 0)):
                IntChebyshev = ml.ml_set_cow(IntChebyshev, ml.ml_mrdivide(ml.ml_neg(1), ml.ml_sub(ml.ml_mpower(i, 2), 1)), ml.ml_add(i, 1))
            elif ml.ml_bool(ml.ml_eq(ml.mod(i, 4), 1)):
                IntChebyshev = ml.ml_set_cow(IntChebyshev, ml.ml_mrdivide(1, ml.ml_add(i, 1)), ml.ml_add(i, 1))
            elif ml.ml_bool(ml.ml_eq(ml.mod(i, 4), 2)):
                IntChebyshev = ml.ml_set_cow(IntChebyshev, ml.ml_mrdivide(ml.ml_neg(1), ml.ml_sub(ml.ml_mpower(i, 2), 1)), ml.ml_add(i, 1))
            else:
                IntChebyshev = ml.ml_set_cow(IntChebyshev, ml.ml_mrdivide(ml.ml_neg(1), ml.ml_sub(i, 1)), ml.ml_add(i, 1))
        F = ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), ml.reshape(ml.ml_get(F, ml.ML_COLON, ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1), ml.ML_COLON), m, p))
        A = ml.ml_mtimes(IntChebyshev, F)
        ff = chebfun(ml.ml_transpose(A), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'coeffs', 'trig')
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(dim_1, 1)) and ml.ml_bool(ml.ml_eq(dim_2, 3)))):
        Mr2 = ultraS.multmat(m, ml.ml_vertcat(0.5, 0, 0.5), 0)
        F = ml.reshape(ml.ml_mtimes(Mr2, ml.reshape(F, m, ml.ml_empty())), m, n, p)
        Msin = trigspec.multmat(p, ml.ml_vertcat(.5j, 0, ml.ml_neg(.5j)))
        F = ml.reshape(ml.ml_mtimes(ml.reshape(F, ml.ml_empty(), p), ml.ml_transpose(Msin)), m, n, p)
        IntChebyshev = ml.zeros(1, m)
        for i in ml.ml_iter(ml.ml_colon(0, ml.ml_sub(m, 1))):
            if ml.ml_bool(ml.ml_eq(ml.mod(i, 4), 0)):
                IntChebyshev = ml.ml_set_cow(IntChebyshev, ml.ml_mrdivide(ml.ml_neg(1), ml.ml_sub(ml.ml_mpower(i, 2), 1)), ml.ml_add(i, 1))
            elif ml.ml_bool(ml.ml_eq(ml.mod(i, 4), 1)):
                IntChebyshev = ml.ml_set_cow(IntChebyshev, ml.ml_mrdivide(1, ml.ml_add(i, 1)), ml.ml_add(i, 1))
            elif ml.ml_bool(ml.ml_eq(ml.mod(i, 4), 2)):
                IntChebyshev = ml.ml_set_cow(IntChebyshev, ml.ml_mrdivide(ml.ml_neg(1), ml.ml_sub(ml.ml_mpower(i, 2), 1)), ml.ml_add(i, 1))
            else:
                IntChebyshev = ml.ml_set_cow(IntChebyshev, ml.ml_mrdivide(ml.ml_neg(1), ml.ml_sub(i, 1)), ml.ml_add(i, 1))
        Listp = ml.ml_sub(ml.ml_sub(ml.ml_transpose(ml.ml_colon(1, p)), ml.floor(ml.ml_mrdivide(p, 2))), 1)
        IntTheta = ml.ml_rdivide(ml.ml_mtimes(ml.ml_neg(1j), ml.ml_sub(ml.ml_power(ml.ml_neg(1), Listp), 1)), Listp)
        IntTheta = ml.ml_set_cow(IntTheta, ml.pi, ml.ml_add(ml.floor(ml.ml_mrdivide(p, 2)), 1))
        F = ml.permute(F, ml.ml_horzcat(1, 3, 2))
        A = ml.zeros(n, 1)
        for k in ml.ml_iter(ml.ml_colon(1, n)):
            A = ml.ml_set_cow(A, ml.ml_mtimes(ml.ml_mtimes(IntChebyshev, ml.ml_get(F, ml.ML_COLON, ml.ML_COLON, k)), IntTheta), k)
        ff = chebfun(A, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'coeffs', 'trig')
    else:
        ml.error('BALLFUN:sum2: Input arguments not supported')
    return ff
