"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@expinteg/gammaFun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
expinteg = LazySymbol('chebfun_nd.translated.expinteg._class', 'expinteg')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def gammaFun(j: Any = _UNSET, k: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(j, 0)):
        g = (lambda k=k: ml.ml_anon((lambda z: ml.ml_rdivide(ml.ml_sub(ml.exp(ml.ml_mtimes(k, z)), 1), z)), '@(z)(exp(k*z)-1)./z'))()
    else:
        g = ml.ml_anon((lambda z: ml.ml_mtimes(0, z)), '@(z)0*z')
        for m in ml.ml_iter(ml.ml_colon(1, j)):
            gm = expinteg.gammaFun(ml.ml_sub(j, m), k)
            g = (lambda g=g, gm=gm, m=m: ml.ml_anon((lambda z: ml.ml_add(ml.ml_get(g, z), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mpower(ml.ml_neg(1), ml.ml_sub(m, 1)), m), ml.ml_get(gm, z)))), '@(z)g(z)+(-1)^(m-1)/m*gm(z)'))()
        if ml.ml_bool(ml.ml_le(j, k)):
            g = (lambda g=g, j=j, k=k: ml.ml_anon((lambda z: ml.ml_rdivide(ml.ml_sub(ml.ml_get(g, z), ml.nchoosek(k, j)), z)), '@(z)(g(z)-nchoosek(k,j))./z'))()
        else:
            g = (lambda g=g: ml.ml_anon((lambda z: ml.ml_rdivide(ml.ml_get(g, z), z)), '@(z)g(z)./z'))()
    return g
