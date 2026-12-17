"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/ultracoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def ultracoeffs(f: Any = _UNSET, n: Any = _UNSET, lam: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, n, lam) if _a is not _UNSET])
    c = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 2)):
        lam = n
        n = ml.ml_empty()
    if ml.ml_bool(ml.ml_le(lam, 0)):
        ml.error('CHEBFUN:chebfun:ultrapoly:invalidLam', 'Ultraspherical polynomials are not defined for lambda <= 0.')
    elif ml.ml_bool(ml.ml_eq(lam, 0.5)):
        c = ml.ml_dispatch('legcoeffs', f, n)
        return c
    elif ml.ml_bool(ml.ml_eq(lam, 1)):
        c = ml.chebcoeffs(f, n, 'kind', 2)
        return c
    ab = ml.ml_sub(lam, 0.5)
    c = ml.ml_dispatch('jaccoeffs', f, n, ab, ab)
    n = ml.ml_sub(ml.size(c, 1), 1)
    nn = ml.ml_transpose(ml.ml_colon(0, n))
    scl = ml.ml_mtimes(ml.ml_rdivide(ml.gamma(ml.ml_mtimes(2, lam)), ml.gamma(ml.ml_add(lam, 0.5))), ml.exp(ml.ml_sub(ml.gammaln(ml.ml_add(ml.ml_add(lam, 0.5), nn)), ml.gammaln(ml.ml_add(ml.ml_mtimes(2, lam), nn)))))
    c = ml.ml_times(scl, c)
    return c
