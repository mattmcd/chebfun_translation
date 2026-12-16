"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/gammaratio.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def gammaratio(m: Any = _UNSET, delta: Any = _UNSET) -> Any:
    ratio = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_le(m, 15)) or ml.ml_bool(ml.ml_lt(m, delta)))):
        ratio = ml.expm(ml.ml_sub(ml.gammaln(ml.ml_add(m, delta)), ml.gammaln(m)))
        return ratio
    if ml.ml_bool(ml.ml_eq(delta, 0)):
        ratio = 1
        return ratio
    fd = ml.floor(delta)
    rd = ml.ml_sub(delta, fd)
    if ml.ml_bool(ml.ml_gt(fd, 1)):
        scl = 1
        for k in ml.ml_iter(ml.ml_colon(0, ml.ml_sub(fd, 1))):
            scl = ml.ml_mtimes(scl, ml.ml_add(ml.ml_add(m, k), rd))
        ratio = ml.ml_mtimes(scl, gammaratio(m, rd))
        return ratio
    ds = ml.ml_mrdivide(ml.ml_mtimes(0.5, ml.ml_mpower(delta, 2)), ml.ml_sub(m, 1))
    s = ds
    j = 1
    while ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_mrdivide(ds, s)), ml.ml_mrdivide(ml.eps, 100))) and ml.ml_bool(ml.ml_lt(j, 100)))):
        j = ml.ml_add(j, 1)
        ds = ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_neg(delta), ml.ml_sub(j, 1)), ml.ml_add(j, 1)), ml.ml_sub(m, 1)), ds)
        s = ml.ml_add(s, ds)
    p2 = ml.ml_mtimes(ml.ml_mtimes(ml.exp(s), ml.sqrt(ml.ml_add(1, ml.ml_mrdivide(delta, ml.ml_sub(m, 1))))), ml.ml_mpower(ml.ml_sub(m, 1), delta))
    g = ml.ml_horzcat(1, ml.ml_mrdivide(1, 12), ml.ml_mrdivide(1, 288), ml.ml_mrdivide(ml.ml_neg(139), 51840), ml.ml_mrdivide(ml.ml_neg(571), 2488320), ml.ml_mrdivide(163879, 209018880), ml.ml_mrdivide(5246819, 75246796800), ml.ml_mrdivide(ml.ml_neg(534703531), 902961561600), ml.ml_mrdivide(ml.ml_neg(4483131259), 86684309913600), ml.ml_mrdivide(432261921612371, 514904800886784000))
    f = (lambda g=g: (lambda z: ml.sum(ml.ml_times(g, ml.ml_horzcat(1, ml.cumprod(ml.ml_rdivide(ml.ones(1, 9), z)))))))()
    ratio = ml.ml_mtimes(p2, ml.ml_mrdivide(ml.ml_get(f, ml.ml_sub(ml.ml_add(m, delta), 1)), ml.ml_get(f, ml.ml_sub(m, 1))))
    return ratio
