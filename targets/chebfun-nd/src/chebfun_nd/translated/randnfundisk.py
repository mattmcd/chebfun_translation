"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/randnfundisk.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
randnfun2 = LazySymbol('chebfun_nd.translated.randnfun2', 'randnfun2')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def randnfundisk(lambda_: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (lambda_,) if _a is not _UNSET])
    f = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        lambda_ = 1
    if ml.ml_bool(ml.ml_gt(lambda_, 1)):
        fsquare = randnfun2(lambda_, ml.ml_mtimes(1.25, ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1)))
    else:
        fsquare = randnfun2(lambda_, ml.ml_mtimes(1.25, ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1)), 'trig')
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, fsquare)
    m = _out_0
    n = _out_1
    m = ml.max(m, n)
    n = ml.round(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(1.25, m), ml.sqrt(2)), ml.pi), 2))
    n = ml.ml_sub(ml.ml_add(n, 1), ml.mod(n, 2))
    m = ml.round(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(m, 1.25), ml.pi), ml.sqrt(2)))
    m = ml.ml_add(m, ml.mod(m, 2))
    r = chebpts(n)
    r = ml.ml_get(r, ml.ml_colon(ml.ml_mrdivide(ml.ml_add(n, 1), 2), ml.ml_end(r, 0, 1)))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, trigpts(m, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)), r)
    tt = _out_0
    rr = _out_1
    F = ml.ml_get(fsquare, ml.ml_times(rr, ml.cos(tt)), ml.ml_times(rr, ml.sin(tt)))
    f = diskfun(F)
    return f
