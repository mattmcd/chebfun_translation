"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/jaccoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
jacpoly = LazySymbol('chebfun_target.translated.jacpoly', 'jacpoly')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def jaccoeffs(f: Any = _UNSET, n: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, n, a, b) if _a is not _UNSET])
    out = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(ml.ml_get(f, 1), 'funs')), 1)) and ml.ml_bool(ml.ml_lt(_nargin, 4)))):
        b = a
        a = n
        n = ml.length(f)
    elif ml.ml_bool(ml.isempty(n)):
        n = ml.length(f)
    if ml.ml_bool(ml.ml_gt(ml.numel(f), 1)):
        out = ml.zeros(n, ml.numel(f))
        f = ml.ml_dispatch('cheb2cell', f)
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
            out = ml.ml_set_cow(out, ml.ml_dispatch('jaccoeffs', ml.ml_cell_get(f, k), n, a, b), ml.ML_COLON, k)
        return out
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(a, 0)) and ml.ml_bool(ml.ml_eq(b, 0)))):
        out = ml.ml_dispatch('legcoeffs', f, n)
        return out
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(a, ml.ml_neg(0.5))) and ml.ml_bool(ml.ml_eq(b, ml.ml_neg(0.5))))):
        out = ml.chebcoeffs(f, n, 'kind', 1)
        nn = ml.ml_colon(0, ml.ml_sub(n, 2))
        scl = ml.repmat(ml.ml_vertcat(1, ml.cumprod(ml.ml_rdivide(ml.ml_add(ml.ml_ctranspose(nn), 0.5), ml.ml_add(ml.ml_ctranspose(nn), 1)))), 1, ml.size(out, 2))
        out = ml.ml_rdivide(out, scl)
        return out
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(a, 0.5)) and ml.ml_bool(ml.ml_eq(b, 0.5)))):
        out = ml.chebcoeffs(f, n, 'kind', 2)
        nn = ml.ml_colon(0, ml.ml_sub(n, 2))
        scl = ml.repmat(ml.ml_vertcat(1, ml.cumprod(ml.ml_rdivide(ml.ml_add(ml.ml_ctranspose(nn), 1.5), ml.ml_add(ml.ml_ctranspose(nn), 1)))), 1, ml.size(out, 2))
        out = ml.ml_rdivide(ml.ml_times(ml.ml_ctranspose(ml.ml_colon(1, n)), out), scl)
        return out
    if ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(f, 'funs')), 1)):
        out = ml.ml_dispatch('jaccoeffs', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), n, a, b)
    else:
        Enorm = jacpoly(ml.ml_colon(0, ml.ml_sub(n, 1)), a, b, ml.ml_getfield(f, 'domain'))
        out = ml.ml_mldivide(Enorm, f)
    return out
