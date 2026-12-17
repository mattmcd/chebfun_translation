"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/deltafun/test_times.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_times(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    dTol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'deltaTol')
    d = deltafun(bndfun(ml.sin), ml.struct('deltaMag', 1, 'deltaLoc', 0))
    pass_ = ml.ml_set(pass_, ml.isempty(ml.ml_times(deltafun(), deltafun())), 1)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isempty(ml.ml_times(deltafun(), d))) and ml.ml_bool(ml.isempty(ml.ml_times(d, deltafun())))), 2)
    f = fun.constructor((lambda x: ml.exp(ml.ml_neg(x))))
    g = bndfun(ml.sin)
    df1 = deltafun(f, ml.ml_empty())
    df2 = deltafun(g, ml.struct('deltaMag', ml.ml_vertcat(0, 0, 0, 0, 1), 'deltaLoc', 0))
    s = ml.ml_times(df1, df2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(s, 'deltaMag'), ml.ml_transpose(ml.ml_horzcat(1, 4, 6, 4, 1))), ml.inf), dTol), 3)
    f = fun.constructor((lambda x: ml.exp(x)))
    g = bndfun(ml.sin)
    df1 = deltafun(f, ml.ml_empty())
    df2 = deltafun(g, ml.struct('deltaMag', ml.ml_vertcat(0, 0, 0, 1), 'deltaLoc', 0))
    s = ml.ml_times(df1, df2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(s, 'deltaMag'), ml.ml_transpose(ml.ml_horzcat(ml.ml_neg(1), 3, ml.ml_neg(3), 1))), ml.inf), dTol), 4)
    a = ml.ml_neg(4)
    b = 4
    f1 = fun.constructor((lambda x: ml.exp(ml.sin(x))), ml.struct('domain', ml.ml_horzcat(a, b)))
    d1 = ml.ml_mtimes(0.5, ml.ml_vertcat(ml.ml_horzcat(0, 1, 0), ml.ml_horzcat(0, 1, 0), ml.ml_horzcat(1, 0, 1)))
    l1 = ml.sort(ml.ml_mtimes(0.9, ml.ml_add(a, ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(b, a), 2), ml.rand(1, 3)))))
    f2 = fun.constructor((lambda x: ml.exp(ml.cos(x))), ml.struct('domain', ml.ml_horzcat(a, b)))
    df1 = deltafun(f1, ml.struct('deltaMag', d1, 'deltaLoc', l1))
    df2 = deltafun(f2, ml.ml_empty())
    s = ml.ml_times(df1, df2)
    pass_ = ml.ml_set(pass_, ml.ml_dispatch('iszero', ml.ml_sub(ml.ml_getfield(s, 'funPart'), ml.ml_times(f1, f2))), 5)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_getfield(s, 'deltaLoc'), ml.sort(l1)), ml.inf), 0), 6)
    c1 = ml.ml_vertcat(ml.feval(ml.diff(f2, 2), ml.ml_get(l1, 1)), ml.ml_mtimes(ml.ml_neg(2), ml.feval(ml.diff(f2, 1), ml.ml_get(l1, 1))), ml.feval(ml.diff(f2, 0), ml.ml_get(l1, 1)))
    c2 = ml.ml_vertcat(ml.feval(ml.ml_sub(ml.diff(f2, 0), ml.diff(f2, 1)), ml.ml_get(l1, 2)), ml.feval(ml.diff(f2, 0), ml.ml_get(l1, 2)), 0)
    c3 = ml.ml_vertcat(ml.feval(ml.diff(f2, 2), ml.ml_get(l1, 3)), ml.ml_mtimes(ml.ml_neg(2), ml.feval(ml.diff(f2, 1), ml.ml_get(l1, 3))), ml.feval(ml.diff(f2, 0), ml.ml_get(l1, 3)))
    deltas1 = ml.ml_mtimes(0.5, ml.ml_horzcat(c1, c2, c3))
    err = ml.ml_sub(ml.ml_getfield(s, 'deltaMag'), deltas1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), dTol), 7)
    d2 = ml.ml_mtimes(0.8, ml.ml_vertcat(ml.ml_horzcat(1, 0, 1), ml.ml_horzcat(0, 1, 0), ml.ml_horzcat(0, 1, 0)))
    l2 = ml.ml_add(0.0010751808168034, ml.sort(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(0.9, ml.ml_sub(b, a)), 2), ml.rand(1, 3))))
    df2 = deltafun(f2, ml.struct('deltaMag', d2, 'deltaLoc', l2))
    s = ml.ml_times(df1, df2)
    pass_ = ml.ml_set(pass_, ml.ml_dispatch('iszero', ml.ml_sub(ml.ml_getfield(s, 'funPart'), ml.ml_times(f1, f2))), 8)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_getfield(s, 'deltaLoc'), ml.sort(ml.union(l1, l2))), ml.inf), 0), 9)
    c1 = ml.ml_vertcat(ml.feval(ml.diff(f1, 0), ml.ml_get(l2, 1)), 0, 0)
    c2 = ml.ml_vertcat(ml.feval(ml.ml_sub(ml.diff(f1, 2), ml.diff(f1, 1)), ml.ml_get(l2, 2)), ml.feval(ml.ml_sub(ml.diff(f1, 0), ml.ml_mtimes(2, ml.diff(f1, 1))), ml.ml_get(l2, 2)), ml.feval(ml.diff(f1, 0), ml.ml_get(l2, 2)))
    c3 = ml.ml_vertcat(ml.feval(ml.diff(f1, 0), ml.ml_get(l2, 3)), 0, 0)
    deltas2 = ml.ml_mtimes(0.8, ml.ml_horzcat(c1, c2, c3))
    err = ml.ml_sub(ml.ml_horzcat(deltas1, deltas2), ml.ml_getfield(s, 'deltaMag'))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), dTol), 10)
    return pass_
