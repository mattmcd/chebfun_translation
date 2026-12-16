"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_range.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_range(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    pass_ = ml.ml_set(pass_, ml.isempty(ml.ml_dispatch('range', chebfun())), 1)
    f = chebfun((lambda x: x), ml.ml_horzcat(ml.ml_neg(1), 0, 1))
    err = ml.abs(ml.ml_sub(ml.ml_dispatch('range', f), 2))
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 2)
    ft = ml.ml_transpose(f)
    err = ml.abs(ml.ml_sub(ml.ml_dispatch('range', ft), 2))
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', ft)), ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 3)
    fa = chebfun((lambda x: ml.ml_horzcat(x, ml.ml_power(x, 2))), ml.ml_horzcat(0, 1, 2))
    fq = ml.ml_dispatch('cheb2quasi', fa)
    err = ml.norm(ml.ml_sub(ml.ml_dispatch('range', fa), ml.ml_horzcat(2, 4)), ml.Inf)
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', fa)), ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 4)
    err = ml.norm(ml.ml_sub(ml.ml_dispatch('range', fq), ml.ml_horzcat(2, 4)), ml.Inf)
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', fq)), ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 5)
    ra = ml.ml_dispatch('range', fa, 2)
    err = ml.norm(ml.ml_sub(ml.feval(ra, x), r_exact(x)), ml.Inf)
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', ra)), ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 6)
    rq = ml.ml_dispatch('range', fq, 2)
    err = ml.norm(ml.ml_sub(ml.feval(rq, x), r_exact(x)), ml.Inf)
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', rq)), ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 7)
    fat = ml.ml_transpose(fa)
    fqt = ml.ml_transpose(fq)
    err = ml.norm(ml.ml_sub(ml.ml_dispatch('range', fat, 2), ml.ml_vertcat(2, 4)), ml.Inf)
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', fa)), ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 8)
    err = ml.norm(ml.ml_sub(ml.ml_dispatch('range', fqt, 2), ml.ml_vertcat(2, 4)), ml.Inf)
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', fq)), ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 9)
    rat = ml.ml_dispatch('range', fat, 1)
    err = ml.norm(ml.ml_sub(ml.feval(rat, x), ml.ml_transpose(r_exact(x))), ml.Inf)
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', rat)), ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 10)
    pass_ = ml.ml_set(pass_, ml.ml_dispatch('iszero', ml.ml_dispatch('range', f, 3)), 11)
    return pass_

def r_exact(x: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    y = ml.zeros(ml.size(x))
    ind1 = ml.ml_le(x, 1)
    y = ml.ml_set(y, ml.ml_sub(ml.ml_get(x, ind1), ml.ml_power(ml.ml_get(x, ind1), 2)), ind1)
    ind2 = ml.ml_gt(x, 1)
    y = ml.ml_set(y, ml.ml_sub(ml.ml_power(ml.ml_get(x, ind2), 2), ml.ml_get(x, ind2)), ind2)
    return y
