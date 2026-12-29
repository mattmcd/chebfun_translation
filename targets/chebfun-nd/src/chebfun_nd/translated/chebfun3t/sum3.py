"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3t/sum3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sum3(f: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f,) if _a is not _UNSET])
    I = ml.ml_empty()
    I1 = ml.ml_empty()
    I2 = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        I = ml.ml_empty()
        return I
    coeffs = ml.ml_getfield(f, 'coeffs')
    rescaleFactor = ml.ml_mtimes(0.5, ml.diff(ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_colon(1, 2))))
    rescaleFactor = ml.ml_mtimes(ml.ml_mtimes(rescaleFactor, 0.5), ml.diff(ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_colon(3, 4))))
    rescaleFactor = ml.ml_mtimes(ml.ml_mtimes(rescaleFactor, 0.5), ml.diff(ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_colon(5, 6))))
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, coeffs)
        nx = _out_0
        ny = _out_1
        nz = _out_2
        I1 = ml.zeros(nx, ny)
        for i in ml.ml_iter(ml.ml_colon(1, nx)):
            for j in ml.ml_iter(ml.ml_colon(1, ny)):
                I1 = ml.ml_set_cow(I1, ml.ml_mtimes(ml.ml_transpose(ml.squeeze(ml.ml_get(coeffs, i, j, ml.ml_colon(1, nz, 2)))), ml.ml_rdivide(2, ml.ml_sub(1, ml.ml_power(ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(nz, 1), 2)), 2)))), i, j)
        I2 = ml.zeros(nx, 1)
        for i in ml.ml_iter(ml.ml_colon(1, nx)):
            I2 = ml.ml_set_cow(I2, ml.ml_mtimes(ml.ml_get(I1, i, ml.ml_colon(1, ny, 2)), ml.ml_rdivide(2, ml.ml_sub(1, ml.ml_power(ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(ny, 1), 2)), 2)))), i)
        I = ml.ml_mtimes(ml.ml_transpose(ml.ml_get(I2, ml.ml_colon(1, nx, 2))), ml.ml_rdivide(2, ml.ml_sub(1, ml.ml_power(ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(nx, 1), 2)), 2))))
    I = ml.ml_mtimes(I, rescaleFactor)
    return I
