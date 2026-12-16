"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_diff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_diff(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(7681)
    xr = ml.ml_sub(ml.ml_mtimes(2, ml.rand(1000, 1)), 1)
    pass_ = ml.ml_set(pass_, ml.isempty(ml.diff(chebfun())), 1)
    f1 = chebfun(ml.sin, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0.5, 1), pref)
    df1 = ml.diff(f1)
    df1_exact = ml.cos
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(df1, xr), ml.ml_get(df1_exact, xr)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(100, ml.ml_dispatch('vscale', df1)), ml.eps)), 2)
    f1t = ml.ml_transpose(f1)
    df1t = ml.diff(f1t, 1, 2)
    df1t_exact = (lambda x: ml.ml_transpose(ml.cos(x)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(df1t, xr), ml.ml_get(df1t_exact, xr)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(100, ml.ml_dispatch('vscale', df1t)), ml.eps)), 3)
    f3 = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0.5, 1), pref)
    df3 = ml.diff(f3)
    df3_exact = (lambda x: ml.ml_horzcat(ml.cos(x), ml.ml_neg(ml.sin(x)), ml.exp(x)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.max(ml.abs(ml.ml_sub(ml.feval(df3, xr), ml.ml_get(df3_exact, xr))))), ml.ml_mtimes(ml.ml_mtimes(1e3, ml.ml_dispatch('vscale', df3)), ml.eps)), 4)
    d2f1 = ml.diff(f1, 2)
    d2f1_exact = (lambda x: ml.ml_neg(ml.sin(x)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(d2f1, xr), ml.ml_get(d2f1_exact, xr)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e4, ml.ml_dispatch('vscale', d2f1)), ml.eps)), 5)
    d2f3 = ml.diff(f3, 2)
    d2f3_exact = (lambda x: ml.ml_horzcat(ml.ml_neg(ml.sin(x)), ml.ml_neg(ml.cos(x)), ml.exp(x)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.max(ml.abs(ml.ml_sub(ml.feval(d2f3, xr), ml.ml_get(d2f3_exact, xr))))), ml.ml_mtimes(ml.ml_mtimes(1e5, ml.ml_dispatch('vscale', d2f3)), ml.eps)), 6)
    df3_col = ml.diff(f3, 1, 2)
    df3_col_exact = (lambda x: ml.ml_horzcat(ml.ml_sub(ml.cos(x), ml.sin(x)), ml.ml_sub(ml.exp(x), ml.cos(x))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.max(ml.abs(ml.ml_sub(ml.feval(df3_col, xr), ml.ml_get(df3_col_exact, xr))))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', df3_col)), ml.eps)), 7)
    df3t_row = ml.diff(ml.ml_transpose(f3), 1, 1)
    df3t_row_exact = (lambda x: ml.ml_transpose(ml.ml_horzcat(ml.ml_sub(ml.cos(x), ml.sin(x)), ml.ml_sub(ml.exp(x), ml.cos(x)))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.max(ml.abs(ml.ml_sub(ml.feval(df3t_row, xr), ml.ml_get(df3t_row_exact, xr))))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', df3t_row)), ml.eps)), 8)
    try:
        df3 = ml.diff(f3, 1, 3)
        pass_ = ml.ml_set(pass_, ml.false, 9)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:diff:dim'), 9)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    domCheck = ml.ml_horzcat(ml.ml_add(ml.ml_get(dom, 1), 0.1), ml.ml_sub(ml.ml_get(dom, 2), 0.1))
    seedRNG(6178)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    pow = ml.ml_neg(0.5)
    op = (lambda dom=dom, pow=pow: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), pow), ml.sin(ml.ml_mtimes(200, x)))))()
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(pow, 0), 'splitting', 'on')
    df = ml.diff(f)
    vals_df = ml.feval(df, x)
    df_exact = (lambda dom=dom, pow=pow: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), ml.ml_sub(pow, 1)), ml.ml_add(ml.ml_mtimes(pow, ml.sin(ml.ml_mtimes(200, x))), ml.ml_times(ml.ml_mtimes(200, ml.ml_sub(x, ml.ml_get(dom, 1))), ml.cos(ml.ml_mtimes(200, x)))))))()
    vals_exact = ml.feval(df_exact, x)
    err = ml.ml_sub(vals_df, vals_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e6, ml.eps), ml.norm(vals_exact, ml.inf))), 10)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.Inf)
    domCheck = ml.ml_horzcat(ml.ml_neg(1e2), 1e2)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    op = (lambda x: ml.ml_rdivide(ml.ml_sub(1, ml.exp(ml.ml_neg(ml.ml_power(x, 2)))), x))
    f = chebfun(op, dom, 'splitting', 'on')
    g = ml.diff(f)
    op_g = (lambda x: ml.ml_add(ml.ml_mtimes(2, ml.exp(ml.ml_neg(ml.ml_power(x, 2)))), ml.ml_rdivide(ml.ml_sub(ml.exp(ml.ml_neg(ml.ml_power(x, 2))), 1), ml.ml_power(x, 2))))
    gVals = ml.feval(g, x)
    gExact = ml.ml_get(op_g, x)
    err = ml.ml_sub(gVals, gExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e3, ml.eps), ml.get(g, 'vscale'))), 11)
    return pass_

def test_df2(x: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    y = ml.zeros(ml.size(x))
    int1 = ml.ml_and(ml.ml_lt(ml.ml_neg(1), x), ml.ml_lt(x, ml.ml_neg(0.5)))
    int2 = ml.ml_and(ml.ml_lt(ml.ml_neg(0.5), x), ml.ml_lt(x, 0.5))
    int3 = ml.ml_and(ml.ml_lt(0.5, x), ml.ml_lt(x, 1))
    y = ml.ml_set(y, ml.cos(ml.ml_get(x, int1)), int1)
    y = ml.ml_set(y, ml.ml_neg(ml.sin(ml.ml_get(x, int2))), int2)
    y = ml.ml_set(y, ml.exp(ml.ml_get(x, int3)), int3)
    return y

def test_d2f2(x: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    y = ml.zeros(ml.size(x))
    int1 = ml.ml_and(ml.ml_lt(ml.ml_neg(1), x), ml.ml_lt(x, ml.ml_neg(0.5)))
    int2 = ml.ml_and(ml.ml_lt(ml.ml_neg(0.5), x), ml.ml_lt(x, 0.5))
    int3 = ml.ml_and(ml.ml_lt(0.5, x), ml.ml_lt(x, 1))
    y = ml.ml_set(y, ml.ml_neg(ml.sin(ml.ml_get(x, int1))), int1)
    y = ml.ml_set(y, ml.ml_neg(ml.cos(ml.ml_get(x, int2))), int2)
    y = ml.ml_set(y, ml.exp(ml.ml_get(x, int3)), int3)
    return y

def test_df4(x: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    y = ml.ml_horzcat(ml.zeros(ml.size(x)), ml.zeros(ml.size(x)))
    int1 = ml.ml_and(ml.ml_lt(ml.ml_neg(1), ml.ml_get(x, ml.ML_COLON)), ml.ml_lt(ml.ml_get(x, ml.ML_COLON), 0))
    int2 = ml.ml_and(ml.ml_lt(0, ml.ml_get(x, ml.ML_COLON)), ml.ml_lt(ml.ml_get(x, ml.ML_COLON), 1))
    y = ml.ml_set(y, ml.cos(ml.ml_get(x, int1)), int1, 1)
    y = ml.ml_set(y, ml.ml_neg(ml.sin(ml.ml_get(x, int1))), int1, 2)
    y = ml.ml_set(y, ml.exp(ml.ml_get(x, int2)), int2, 1)
    y = ml.ml_set(y, ml.exp(ml.ml_get(x, int2)), int2, 2)
    return y
