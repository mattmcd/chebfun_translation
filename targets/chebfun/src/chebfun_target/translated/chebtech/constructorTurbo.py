"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/constructorTurbo.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def constructorTurbo(f: Any = _UNSET, op: Any = _UNSET, pref: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.ml_not(ml.isnan(ml.ml_getfield(pref, 'fixedLength')))):
        n = ml.ml_getfield(pref, 'fixedLength')
    else:
        n = ml.ml_mtimes(2, ml.length(f))
    rhoCheb = ml.exp(ml.ml_mrdivide(ml.abs(ml.log(ml.ml_eps())), ml.length(f)))
    rho = ml.ml_mpower(rhoCheb, ml.ml_mrdivide(2, 3))
    c = chebCoeffsTurbo(op, rho, n)
    if ml.ml_bool(ml.isreal(f)):
        f = ml.ml_setfield(f, 'coeffs', ml.real(c))
    elif ml.ml_bool(ml.isreal(ml.ml_mtimes(1j, f))):
        f = ml.ml_setfield(f, 'coeffs', ml.imag(c))
    else:
        f = ml.ml_setfield(f, 'coeffs', c)
    return f

def chebCoeffsTurbo(f: Any = _UNSET, rho: Any = _UNSET, n: Any = _UNSET) -> Any:
    c = ml.ml_empty()
    K = ml.ml_mtimes(4, n)
    g = (lambda f=f, rho=rho: (lambda z: ml.ml_get(f, ml.ml_mrdivide(ml.ml_add(ml.ml_mtimes(rho, z), ml.ml_rdivide(1, ml.ml_mtimes(rho, z))), 2))))()
    z = ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), ml.ml_transpose(ml.ml_colon(0, ml.ml_sub(K, 1), 1))), K))
    c = ml.bsxfun(ml.ml_rdivide, ml.ml_mrdivide(ml.fft(ml.ml_get(g, z)), K), ml.ml_power(rho, ml.ml_transpose(ml.ml_colon(0, ml.ml_sub(K, 1), 1))))
    c = ml.ml_vertcat(ml.ml_get(c, 1, ml.ML_COLON), ml.ml_mtimes(2, ml.ml_get(c, ml.ml_colon(2, n), ml.ML_COLON)))
    return c
