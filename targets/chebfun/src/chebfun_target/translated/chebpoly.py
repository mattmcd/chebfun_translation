"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/chebpoly.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebpoly(n: Any = _UNSET, d: Any = _UNSET, kind: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (n, d, kind) if _a is not _UNSET])
    f = ml.ml_empty()
    c = ml.ml_empty()
    defaultKind = 1
    if ml.ml_bool((ml.ml_bool(ml.any(ml.ml_lt(n, 0))) or ml.ml_bool(ml.any(ml.ml_ne(ml.mod(n, 1), 0))))):
        ml.error('CHEBFUN:chebpoly:integern', 'The first argument must be a vector of nonnegative integers.')
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        d = ml.ml_getfield(chebfunpref(), 'domain')
        kind = defaultKind
    elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
        if ml.ml_bool(ml.ml_gt(ml.numel(d), 1)):
            kind = defaultKind
        else:
            kind = d
            d = ml.ml_getfield(chebfunpref(), 'domain')
    if ml.ml_bool(ml.ml_not((ml.ml_bool(ml.ml_eq(kind, 1)) or ml.ml_bool(ml.ml_eq(kind, 2))))):
        ml.error('CHEBFUN:chebpoly:kind', 'CHEBPOLY(N, KIND) only supports KIND = 1 or KIND = 2.')
    if ml.ml_bool(ml.any(ml.isinf(d))):
        ml.error('CHEBFUN:chebpoly:infdomain', 'Chebyshev polynomials are not defined over an unbounded domain.')
    N = ml.ml_add(ml.max(n), 1)
    M = ml.numel(n)
    c = ml.zeros(N, M)
    c = ml.ml_set_cow(c, ml.eye(M), ml.ml_add(n, 1), ml.ML_COLON)
    if ml.ml_bool(ml.ml_eq(kind, 2)):
        c = ml.ml_mldivide(ultraS.convertmat(N, 0, 0), c)
    f = chebfun(c, ml.ml_get(d, ml.ml_horzcat(1, ml.ml_end(d, 0, 1))), 'coeffs')
    if ml.ml_bool(ml.ml_gt(ml.numel(d), 2)):
        f = ml.ml_dispatch('restrict', f, d)
    if ml.ml_bool(ml.ml_gt(ml.size(n, 1), 1)):
        f = ml.ml_transpose(f)
    return f
