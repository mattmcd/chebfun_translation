"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_rank.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_rank() -> Any:
    pass_ = ml.ml_empty()
    C = 1
    ff = (lambda C=C: ml.ml_anon((lambda x, y, z: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(C, ml.ml_power(ml.ml_add(ml.ml_sub(ml.ml_power(x, 2), ml.ml_power(y, 2)), ml.ml_power(z, 2)), 2))))), '@(x,y,z)1./(1+C*(x.^2-y.^2+z.^2).^2)'))()
    f = chebfun3(ff)
    r = ml.rank(f)
    m = ml.length(f)
    if ml.ml_bool(ml.ml_le(r, 30)):
        pass_ = ml.ml_set_cow(pass_, 1, 1)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, 1)
    if ml.ml_bool(ml.ml_le(m, 100)):
        pass_ = ml.ml_set_cow(pass_, 1, 2)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, 2)
    C = 10
    ff = (lambda C=C: ml.ml_anon((lambda x, y, z: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(C, ml.ml_power(ml.ml_add(ml.ml_sub(ml.ml_power(x, 2), ml.ml_power(y, 2)), ml.ml_power(z, 2)), 2))))), '@(x,y,z)1./(1+C*(x.^2-y.^2+z.^2).^2)'))()
    f = chebfun3(ff)
    r = ml.rank(f)
    m = ml.length(f)
    if ml.ml_bool(ml.ml_le(r, 60)):
        pass_ = ml.ml_set_cow(pass_, 1, 3)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, 3)
    if ml.ml_bool(ml.ml_le(m, 300)):
        pass_ = ml.ml_set_cow(pass_, 1, 4)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, 4)
    ff = ml.ml_anon((lambda x, y, z: ml.ml_times(ml.real(ml.airy(ml.ml_mtimes(5, ml.ml_add(ml.ml_add(x, ml.ml_power(y, 2)), ml.ml_power(z, 2))))), ml.real(ml.airy(ml.ml_mtimes(ml.ml_neg(5), ml.ml_add(ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)), ml.ml_power(z, 2))))))), '@(x,y,z)real(airy(5*(x+y.^2+z.^2))).*real(airy(-5*(x.^2+y.^2+z.^2)))')
    f = chebfun3(ff)
    r = ml.rank(f)
    m = ml.length(f)
    if ml.ml_bool(ml.ml_le(r, 60)):
        pass_ = ml.ml_set_cow(pass_, 1, 5)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, 5)
    if ml.ml_bool(ml.ml_le(m, 200)):
        pass_ = ml.ml_set_cow(pass_, 1, 6)
    else:
        pass_ = ml.ml_set_cow(pass_, 0, 6)
    return pass_
