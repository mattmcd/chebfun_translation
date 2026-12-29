"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/standardChop.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def standardChop(coeffs: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (coeffs, tol) if _a is not _UNSET])
    cutoff = ml.ml_empty()
    envelope = ml.ml_empty()
    m = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        p = chebfunpref()
        tol = ml.ml_getfield(p, 'chebfuneps')
    if ml.ml_bool(ml.ml_ge(tol, 1)):
        cutoff = 1
        return cutoff
    n = ml.length(coeffs)
    cutoff = n
    if ml.ml_bool(ml.ml_lt(n, 17)):
        return cutoff
    b = ml.abs(coeffs)
    m = ml.ml_mtimes(ml.ml_get(b, ml.ml_end(b, 0, 1)), ml.ones(n, 1))
    for j in ml.ml_iter(ml.ml_colon(ml.ml_sub(n, 1), 1, ml.ml_neg(1))):
        m = ml.ml_set_cow(m, ml.max(ml.ml_get(b, j), ml.ml_get(m, ml.ml_add(j, 1))), j)
    if ml.ml_bool(ml.ml_eq(ml.ml_get(m, 1), 0)):
        cutoff = 1
        return cutoff
    envelope = ml.ml_mrdivide(m, ml.ml_get(m, 1))
    for j in ml.ml_iter(ml.ml_colon(2, n)):
        j2 = ml.round(ml.ml_add(ml.ml_mtimes(1.25, j), 5))
        if ml.ml_bool(ml.ml_gt(j2, n)):
            return cutoff
        e1 = ml.ml_get(envelope, j)
        e2 = ml.ml_get(envelope, j2)
        r = ml.ml_mtimes(3, ml.ml_sub(1, ml.ml_mrdivide(ml.log(e1), ml.log(tol))))
        plateau = ml.ml_or(ml.ml_eq(e1, 0), ml.ml_gt(ml.ml_mrdivide(e2, e1), r))
        if ml.ml_bool(plateau):
            plateauPoint = ml.ml_sub(j, 1)
            break
    if ml.ml_bool(ml.ml_eq(ml.ml_get(envelope, plateauPoint), 0)):
        cutoff = plateauPoint
    else:
        j3 = ml.sum(ml.ml_ge(envelope, ml.ml_mpower(tol, ml.ml_mrdivide(7, 6))))
        if ml.ml_bool(ml.ml_lt(j3, j2)):
            j2 = ml.ml_add(j3, 1)
            envelope = ml.ml_set_cow(envelope, ml.ml_mpower(tol, ml.ml_mrdivide(7, 6)), j2)
        cc = ml.log10(ml.ml_get(envelope, ml.ml_colon(1, j2)))
        cc = ml.ml_get(cc, ml.ML_COLON)
        cc = ml.ml_add(cc, ml.ml_ctranspose(ml.linspace(0, ml.ml_mtimes(ml.ml_mrdivide(ml.ml_neg(1), 3), ml.log10(tol)), j2)))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, cc)
        d = _out_1
        cutoff = ml.max(ml.ml_sub(d, 1), 1)
    return cutoff
