"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spinscheme/test_phiFun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
expinteg = LazySymbol('chebfun_nd.translated.expinteg._class', 'expinteg')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_phiFun() -> Any:
    pass_ = ml.ml_empty()
    tol = 1e-12
    phi0ex = ml.ml_anon((lambda z: ml.exp(z)), '@(z)exp(z)')
    phi1ex = ml.ml_anon((lambda z: ml.ml_rdivide(ml.ml_sub(ml.exp(z), 1), z)), '@(z)(exp(z)-1)./z')
    phi2ex = ml.ml_anon((lambda z: ml.ml_rdivide(ml.ml_sub(ml.ml_sub(ml.exp(z), z), 1), ml.ml_power(z, 2))), '@(z)(exp(z)-z-1)./z.^2')
    phi3ex = ml.ml_anon((lambda z: ml.ml_rdivide(ml.ml_sub(ml.ml_sub(ml.ml_sub(ml.exp(z), ml.ml_mrdivide(ml.ml_power(z, 2), 2)), z), 1), ml.ml_power(z, 3))), '@(z)(exp(z)-z.^2/2-z-1)./z.^3')
    phi0 = expinteg.phiFun(0)
    phi1 = expinteg.phiFun(1)
    phi2 = expinteg.phiFun(2)
    phi3 = expinteg.phiFun(3)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.ml_horzcat(ml.ml_colon(ml.ml_neg(10), ml.ml_neg(1)), ml.ml_colon(1, 10)))
    xx = _out_0
    yy = _out_1
    zz = ml.ml_add(xx, ml.ml_mtimes(1j, yy))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.max(ml.max(ml.abs(ml.ml_sub(ml.ml_get(phi0, zz), ml.ml_get(phi0ex, zz))))), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.max(ml.max(ml.abs(ml.ml_sub(ml.ml_get(phi1, zz), ml.ml_get(phi1ex, zz))))), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.max(ml.max(ml.abs(ml.ml_sub(ml.ml_get(phi2, zz), ml.ml_get(phi2ex, zz))))), tol), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.max(ml.max(ml.abs(ml.ml_sub(ml.ml_get(phi3, zz), ml.ml_get(phi3ex, zz))))), tol), 4)
    return pass_
