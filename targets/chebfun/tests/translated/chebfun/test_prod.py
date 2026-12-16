"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_prod.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_prod(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.eps)
    f = chebfun((lambda x: ml.ml_add(x, 2)), pref)
    fa = ml.ml_horzcat(f, f)
    err = ml.abs(ml.ml_sub(ml.prod(f), ml.ml_mtimes(27, ml.exp(ml.ml_neg(2)))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1)
    err = ml.abs(ml.ml_sub(ml.prod(ml.ml_transpose(f)), ml.ml_mtimes(27, ml.exp(ml.ml_neg(2)))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 2)
    err = ml.norm(ml.abs(ml.ml_sub(ml.prod(fa), ml.ml_horzcat(ml.ml_mtimes(27, ml.exp(ml.ml_neg(2))), ml.ml_mtimes(27, ml.exp(ml.ml_neg(2)))))), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 3)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.prod(fa), ml.prod(fa, 1)), 4)
    err = ml.norm(ml.abs(ml.ml_sub(ml.prod(ml.ml_transpose(fa)), ml.ml_transpose(ml.ml_horzcat(ml.ml_mtimes(27, ml.exp(ml.ml_neg(2))), ml.ml_mtimes(27, ml.exp(ml.ml_neg(2))))))), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 5)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.prod(ml.ml_transpose(fa)), ml.prod(ml.ml_transpose(fa), 2)), 6)
    fq = ml.ml_dispatch('cheb2quasi', fa)
    err = ml.norm(ml.abs(ml.ml_sub(ml.prod(fq), ml.ml_horzcat(ml.ml_mtimes(27, ml.exp(ml.ml_neg(2))), ml.ml_mtimes(27, ml.exp(ml.ml_neg(2)))))), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 7)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.prod(fq), ml.prod(fq, 1)), 8)
    err = ml.norm(ml.abs(ml.ml_sub(ml.prod(ml.ml_transpose(fq)), ml.ml_transpose(ml.ml_horzcat(ml.ml_mtimes(27, ml.exp(ml.ml_neg(2))), ml.ml_mtimes(27, ml.exp(ml.ml_neg(2))))))), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 9)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.prod(ml.ml_transpose(fq)), ml.prod(ml.ml_transpose(fq), 2)), 10)
    f = chebfun((lambda x: x), pref)
    fa = ml.ml_horzcat(f, f)
    pfa2 = ml.prod(fa, 2)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.ml_getfield(pfa2, 'isTransposed')), 11)
    err = ml.norm(ml.ml_sub(ml.ml_power(f, 2), pfa2), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 12)
    pfat2 = ml.prod(ml.ml_transpose(fa), 1)
    pass_ = ml.ml_set(pass_, ml.ml_getfield(pfat2, 'isTransposed'), 13)
    err = ml.norm(ml.ml_sub(ml.ml_power(ml.ml_transpose(f), 2), pfat2), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 14)
    fq = ml.ml_dispatch('cheb2quasi', fa)
    pfq2 = ml.prod(fq, 2)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.ml_getfield(pfq2, 'isTransposed')), 15)
    err = ml.norm(ml.ml_sub(ml.ml_power(f, 2), pfq2), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 16)
    pfqt2 = ml.prod(ml.ml_transpose(fq), 1)
    pass_ = ml.ml_set(pass_, ml.ml_getfield(pfat2, 'isTransposed'), 17)
    err = ml.norm(ml.ml_sub(ml.ml_power(ml.ml_transpose(f), 2), pfqt2), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 18)
    return pass_
