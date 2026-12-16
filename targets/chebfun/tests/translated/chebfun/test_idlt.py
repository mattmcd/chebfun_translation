"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_idlt.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
legpoly = LazySymbol('chebfun_target.translated.legpoly', 'legpoly')
legpts = LazySymbol('chebfun_target.translated.legpts', 'legpts')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_idlt(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(42)
    n = 10
    x = legpts(n)
    r = ml.ml_rdivide(ml.rand(n, 1), ml.ml_ctranspose(ml.ml_colon(1, n)))
    rr = ml.ml_horzcat(r, r)
    tol = ml.ml_mtimes(ml.ml_mtimes(100, n), ml.eps)
    P = legpoly(ml.ml_colon(0, ml.ml_sub(n, 1)))
    N = 5001
    R = ml.ml_rdivide(ml.rand(N, 1), ml.ml_ctranspose(ml.ml_colon(1, N)))
    RR = ml.ml_horzcat(R, R)
    Tol = ml.ml_mtimes(ml.ml_mtimes(100, N), ml.eps)
    err = ml.norm(ml.ml_sub(ml.ml_mldivide(ml.ml_get(P, x), r), chebfun.idlt(r)), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1)
    err = ml.norm(ml.ml_sub(ml.ml_mldivide(ml.ml_get(P, x), rr), chebfun.idlt(rr)), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 2)
    err = ml.norm(ml.ml_sub(ml.ml_mldivide(ml.ml_get(P, x), r), idlt_direct(r)), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 3)
    err = ml.norm(ml.ml_sub(idlt_direct(R), chebfun.idlt(R)), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, Tol), 4)
    err = ml.norm(ml.ml_sub(idlt_direct(RR), chebfun.idlt(RR)), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, Tol), 5)
    err = ml.norm(ml.ml_sub(chebfun.dlt(chebfun.idlt(r)), r), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 6)
    err = ml.norm(ml.ml_sub(chebfun.dlt(chebfun.idlt(R)), R), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, Tol), 7)
    return pass_

def idlt_direct(c: Any = _UNSET) -> Any:
    v = ml.ml_empty()
    N = ml.size(c, 1)
    if ml.ml_bool(ml.ml_eq(N, 0)):
        v = ml.ml_add(1, ml.ml_mtimes(0, c))
        return v
    _out_0, _out_1 = ml.ml_call_nargout(2, legpts, N)
    x = _out_0
    w = _out_1
    c = ml.bsxfun(ml.ml_times, ml.ml_transpose(w), c)
    Pm1 = ml.ml_add(1, ml.ml_mtimes(0, x))
    P = x
    v = ml.ml_mtimes(0, c)
    v = ml.ml_set(v, ml.sum(c, 1), 1, ml.ML_COLON)
    v = ml.ml_set(v, ml.ml_mtimes(ml.ml_transpose(x), c), 2, ml.ML_COLON)
    for n in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(N, 2))):
        Pp1 = ml.ml_sub(ml.ml_mtimes(ml.ml_sub(2, ml.ml_mrdivide(1, ml.ml_add(n, 1))), ml.ml_times(P, x)), ml.ml_mtimes(ml.ml_sub(1, ml.ml_mrdivide(1, ml.ml_add(n, 1))), Pm1))
        Pm1 = P
        P = Pp1
        v = ml.ml_set(v, ml.ml_mtimes(ml.ml_transpose(P), c), ml.ml_add(n, 2), ml.ML_COLON)
    v = ml.bsxfun(ml.ml_times, ml.ml_add(ml.ml_transpose(ml.ml_colon(0, ml.ml_sub(N, 1))), 0.5), v)
    return v
