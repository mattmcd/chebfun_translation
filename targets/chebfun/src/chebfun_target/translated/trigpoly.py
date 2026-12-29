"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/trigpoly.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def trigpoly(n: Any = _UNSET, d: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (n, d) if _a is not _UNSET])
    f = ml.ml_empty()
    c = ml.ml_empty()
    if ml.ml_bool(ml.any(ml.ml_ne(ml.mod(n, 1), 0))):
        ml.error('CHEBFUN:trigpoly:integern', 'The first argument must be a vector of integers.')
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        d = ml.ml_getfield(chebfunpref(), 'domain')
    if ml.ml_bool(ml.any(ml.isinf(d))):
        ml.error('CHEBFUN:trigpoly:infdomain', 'Trigonometric polynomial construction is not allowed on unbounded domain.')
    if ml.ml_bool(ml.ml_gt(ml.numel(d), 2)):
        ml.error('CHEBFUN:trigpoly:breakpoints', 'Trigonometric polynomials can not be constructed on domains with break points.')
    N = ml.ml_add(ml.max(ml.abs(n)), 1)
    c = ml.zeros(ml.ml_sub(ml.ml_mtimes(2, N), 1), ml.numel(n))
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(n))):
        c = ml.ml_set_cow(c, 1, ml.ml_sub(N, ml.ml_get(n, k)), k)
    f = chebfun(c, ml.ml_get(d, ml.ml_horzcat(1, ml.ml_end(d, 0, 1))), 'periodic', 'coeffs')
    if ml.ml_bool(ml.ml_gt(ml.size(n, 1), 1)):
        f = ml.ml_transpose(f)
    return f
