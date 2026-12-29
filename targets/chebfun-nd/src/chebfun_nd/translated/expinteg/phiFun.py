"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@expinteg/phiFun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
expinteg = LazySymbol('chebfun_nd.translated.expinteg._class', 'expinteg')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def phiFun(l: Any = _UNSET) -> Any:
    phi = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(l, 0)):
        phi = ml.ml_anon((lambda z: ml.exp(z)), '@(z)exp(z)')
    else:
        f = expinteg.phiFun(ml.ml_sub(l, 1))
        phi = (lambda f=f, l=l: ml.ml_anon((lambda z: ml.ml_rdivide(ml.ml_sub(ml.ml_get(f, z), ml.ml_mrdivide(1, ml.factorial(ml.ml_sub(l, 1)))), z)), '@(z)(f(z)-1/factorial(l-1))./z'))()
    return phi
