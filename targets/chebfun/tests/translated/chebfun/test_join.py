"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_join.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
quasimatrix = LazySymbol('chebfun_target.translated.quasimatrix', 'quasimatrix')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_join(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(7681)
    xr = ml.ml_sub(ml.ml_mtimes(2, ml.rand(1000, 1)), 1)
    f_op = ml.sin
    f1 = chebfun(f_op, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0))
    f2 = chebfun(f_op, ml.ml_horzcat(0, 0.5, 1))
    f = ml.join(f1, f2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, xr), ml.ml_get(f_op, xr)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 1)
    f_op = (lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x)))
    f1 = chebfun(f_op, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0))
    f2 = chebfun(f_op, ml.ml_horzcat(0, 0.5, 1))
    f = ml.join(f1, f2)
    err = ml.ml_sub(ml.feval(f, xr), ml.ml_get(f_op, xr))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 2)
    f1q = quasimatrix(f1)
    f2q = quasimatrix(f2)
    fq = ml.join(f1q, f2q)
    err = ml.ml_sub(ml.feval(fq, xr), ml.ml_get(f_op, xr))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', fq)), ml.eps)), 3)
    ft = ml.join(ml.ml_transpose(f1), ml.ml_transpose(f2))
    err = ml.ml_sub(ml.feval(ft, xr), ml.ml_transpose(ml.ml_get(f_op, xr)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_getfield(ft, 'isTransposed')) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', ft)), ml.eps)))), 4)
    ftq = ml.join(ml.ml_transpose(f1q), ml.ml_transpose(f2q))
    err = ml.ml_sub(ml.feval(ftq, xr), ml.ml_transpose(ml.ml_get(f_op, xr)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_getfield(ml.ml_get(ftq, 1, ml.ML_COLON), 'isTransposed')) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', ftq)), ml.eps)))), 5)
    f = chebfun(ml.sin, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0))
    g = chebfun(ml.cos, ml.ml_horzcat(1, 1.5, 2))
    h = ml.join(f, g)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isequal(ml.ml_getfield(h, 'domain'), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h, xr), h_exact_fun(xr)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)))), 6)
    try:
        f = ml.join(f1, ml.ml_transpose(f2))
        pass_ = ml.ml_set(pass_, ml.false, 7)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:join:columnJoin:trans')) or ml.ml_bool(ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:join:dim'))), 7)
    op1 = (lambda x: ml.ml_rdivide(ml.sin(x), ml.ml_add(x, 1)))
    op2 = (lambda x: ml.sin(x))
    f = chebfun(op1, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0), 'exps', ml.ml_horzcat(ml.ml_neg(1), 0, 0))
    g = chebfun(op2, ml.ml_horzcat(1, 2))
    h = ml.join(f, g)
    x = ml.sort(xr)
    h_vals = ml.feval(h, x)
    ind = ml.ml_lt(x, 0)
    indComp = ml.ml_not(ind)
    h_exact1 = ml.feval(op1, ml.ml_get(x, ind))
    h_exact2 = ml.feval(op2, ml.ml_add(ml.ml_get(x, indComp), 1))
    h_exact = ml.ml_vertcat(h_exact1, h_exact2)
    err = ml.ml_sub(h_exact, h_vals)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isequal(ml.ml_getfield(h, 'domain'), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 1))) and ml.ml_bool(ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e5, ml.ml_dispatch('vscale', h)), ml.eps)))), 8)
    domf = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_neg(3))
    domg = ml.ml_horzcat(1, ml.Inf)
    domCheck = ml.ml_horzcat(ml.ml_neg(1e2), 1e2)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    opf = (lambda x: ml.ml_times(x, ml.exp(x)))
    f = chebfun(opf, domf)
    opg = (lambda x: ml.ml_rdivide(ml.ml_sub(1, ml.exp(ml.ml_neg(x))), x))
    g = chebfun(opg, domg)
    h = ml.join(f, g)
    x = ml.sort(x)
    h_vals = ml.feval(h, x)
    ind = ml.ml_lt(x, ml.ml_neg(3))
    indComp = ml.ml_not(ind)
    h_exactf = ml.feval(opf, ml.ml_get(x, ind))
    h_exactg = ml.feval(opg, ml.ml_add(ml.ml_get(x, indComp), ml.ml_sub(ml.ml_get(domg, 1), ml.ml_get(domf, 2))))
    h_exact = ml.ml_vertcat(h_exactf, h_exactg)
    err = ml.ml_sub(h_exact, h_vals)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isequal(ml.ml_getfield(h, 'domain'), ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_neg(3), ml.Inf))) and ml.ml_bool(ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.ml_dispatch('vscale', h)), ml.eps)))), 9)
    return pass_

def h_exact_fun(x: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    y = ml.zeros(ml.size(x))
    xl_ind = ml.ml_le(x, 0)
    xl = ml.ml_get(x, xl_ind)
    y = ml.ml_set(y, ml.sin(xl), xl_ind)
    xr_ind = ml.ml_gt(x, 0)
    xr = ml.ml_get(x, xr_ind)
    y = ml.ml_set(y, ml.cos(ml.ml_add(xr, 1)), xr_ind)
    return y
