"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/sum3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
trigspec = LazySymbol('chebfun_target.translated.trigspec._class', 'trigspec')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sum3(f: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f,) if _a is not _UNSET])
    I = ml.ml_empty()
    IntChebyshev = ml.ml_empty()
    IntTheta = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        I = ml.ml_empty()
        return I
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, f)
    m = _out_0
    n = _out_1
    p = _out_2
    m = ml.ml_add(m, 2)
    p = ml.ml_add(p, 2)
    F = ml.ml_dispatch('coeffs3', f, m, n, p)
    F = ml.reshape(ml.ml_get(F, ml.ML_COLON, ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1), ml.ML_COLON), m, p)
    F = ml.ml_vertcat(ml.ml_horzcat(ml.zeros(m, 1), F, ml.zeros(m, 1)), ml.zeros(2, ml.ml_add(p, 2)))
    m = ml.ml_add(m, 2)
    p = ml.ml_add(p, 2)
    Msin = trigspec.multmat(p, ml.ml_vertcat(0.5j, 0, ml.ml_neg(0.5j)))
    Mr2 = ultraS.multmat(m, ml.ml_vertcat(0.5, 0, 0.5), 0)
    F = ml.ml_mtimes(ml.ml_mtimes(Mr2, F), ml.ml_transpose(Msin))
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
    IntTheta = ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), IntTheta)
    if ml.ml_bool(ml.ml_gt(_nargin, 1)):
        IntChebyshev = ml.ml_times(ml.ml_power(ml.ml_neg(1), ml.ml_colon(0, ml.ml_sub(m, 1))), IntChebyshev)
    I = ml.ml_mtimes(ml.ml_mtimes(IntChebyshev, F), IntTheta)
    if ml.ml_bool(ml.ml_getfield(f, 'isReal')):
        I = ml.real(I)
    return I
