"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_max.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_max(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    f = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(6178)
    xr = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, chebfun())
    y = _out_0
    x = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isempty(y)) and ml.ml_bool(ml.isempty(x))), 1)
    f = chebfun((lambda x: ml.ml_times(ml.ml_add(ml.ml_sub(ml.ml_power(ml.ml_sub(x, 0.2), 3), ml.ml_sub(x, 0.2)), 1), ml.sec(ml.ml_sub(x, 0.2)))), pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, f)
    y = _out_0
    x = _out_1
    y_exact = 1.884217141925336
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_le(ml.abs(ml.ml_sub(y, y_exact)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))) and ml.ml_bool(ml.all(ml.ml_le(ml.abs(ml.ml_sub(ml.feval(f, x), y_exact)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps))))), 2)
    f = chebfun((lambda x: ml.ml_times(ml.ml_add(ml.ml_sub(ml.ml_power(ml.ml_sub(x, 0.2), 3), ml.ml_sub(x, 0.2)), 1), ml.sec(ml.ml_sub(x, 0.2)))), ml.linspace(ml.ml_neg(1), 1, 10), pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, f)
    y = _out_0
    x = _out_1
    y_exact = 1.884217141925336
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_le(ml.abs(ml.ml_sub(y, y_exact)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))) and ml.ml_bool(ml.all(ml.ml_le(ml.abs(ml.ml_sub(ml.feval(f, x), y_exact)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps))))), 3)
    f = chebfun(ml.ml_cell(((lambda x: ml.exp(ml.ml_mtimes(ml.ml_add(1, 1j), x))), (lambda x: ml.ml_sub(1, ml.ml_mrdivide(x, 10))))), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, f)
    y = _out_0
    x = _out_1
    y_exact = 1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_le(ml.abs(ml.ml_sub(y, y_exact)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))) and ml.ml_bool(ml.all(ml.ml_le(ml.abs(ml.ml_sub(ml.feval(f, x), y_exact)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps))))), 4)
    f = chebfun(ml.ml_cell((ml.ml_neg(1), 1, 2)), ml.ml_horzcat(ml.ml_neg(1), 0, 1, 2))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, f)
    y = _out_0
    ignored = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_eq(y, 2), 5)
    _nested_tmp = ml.ml_set(ml.ml_getfield_or_empty(f, 'pointValues'), 10, 1, 1)
    f = ml.ml_setfield(f, 'pointValues', _nested_tmp)
    _nested_tmp = ml.ml_set(ml.ml_getfield_or_empty(f, 'pointValues'), ml.ml_neg(10), 3, 1)
    f = ml.ml_setfield(f, 'pointValues', _nested_tmp)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, f)
    y = _out_0
    x = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(y, 10)) and ml.ml_bool(ml.ml_eq(x, ml.ml_neg(1)))), 6)
    f = chebfun((lambda x: ml.ml_add(ml.ml_power(ml.sin(x), 2), ml.sin(ml.ml_power(x, 2)))), ml.ml_horzcat(0, 4))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, f, 'local')
    y = _out_0
    x = _out_1
    y_exact = ml.ml_vertcat(1.923771282655145, 1.117294907913736, 1.343997479566445)
    x_exact = ml.ml_vertcat(1.323339426259694, 2.781195946808315, 3.776766383330969)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.numel(ml.ml_eq(y, 3))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(y, y_exact), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))), 7)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(10, x)), ml.cos(ml.ml_mtimes(10, x)), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0.5, 1))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, f)
    y = _out_0
    x = _out_1
    y_exact = ml.ml_horzcat(1, 1, ml.exp(1))
    fx = ml.feval(f, ml.ml_get(x, ml.ML_COLON))
    fx = ml.ml_horzcat(ml.ml_get(fx, 1, 1), ml.ml_get(fx, 2, 2), ml.ml_get(fx, 3, 3))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_le(ml.abs(ml.ml_sub(ml.ml_get(y, ml.ML_COLON), ml.ml_get(y_exact, ml.ML_COLON))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))) and ml.ml_bool(ml.all(ml.ml_le(ml.abs(ml.ml_sub(ml.ml_get(fx, ml.ML_COLON), ml.ml_get(y_exact, ml.ML_COLON))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps))))), 8)
    f = chebfun((lambda x: ml.ml_horzcat(ml.exp(ml.ml_mtimes(ml.ml_add(1, 1j), x)), ml.sec(ml.ml_mtimes(1j, ml.ml_sub(x, 0.5))))), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, f)
    y = _out_0
    x = _out_1
    y_exact = ml.ml_horzcat(ml.exp(ml.ml_add(1, 1j)), 1)
    fx = ml.feval(f, ml.ml_get(x, ml.ML_COLON))
    fx = ml.ml_horzcat(ml.ml_get(fx, 1, 1), ml.ml_get(fx, 2, 2))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_le(ml.abs(ml.ml_sub(ml.ml_get(y, ml.ML_COLON), ml.ml_get(y_exact, ml.ML_COLON))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))) and ml.ml_bool(ml.all(ml.ml_le(ml.abs(ml.ml_sub(ml.ml_get(fx, ml.ML_COLON), ml.ml_get(y_exact, ml.ML_COLON))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps))))), 9)
    op = (lambda x: ml.ml_add(ml.ml_power(ml.sin(x), 2), ml.sin(ml.ml_power(x, 2))))
    f = chebfun((lambda op=op: (lambda x: ml.ml_horzcat(ml.ml_get(op, x), ml.ml_get(op, ml.ml_mrdivide(x, 2)))))(), ml.ml_horzcat(0, 4))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, f, 'local')
    y = _out_0
    x = _out_1
    y_exact = ml.ml_vertcat(ml.ml_horzcat(1.923771282655145, 1.923771282655145), ml.ml_horzcat(1.117294907913736, ml.NaN), ml.ml_horzcat(1.343997479566445, ml.NaN))
    x_exact = ml.ml_vertcat(ml.ml_horzcat(1.323339426259694, 2.646678852519388), ml.ml_horzcat(2.781195946808315, ml.NaN), ml.ml_horzcat(3.776766383330969, ml.NaN))
    fx1 = ml.feval(f, ml.ml_get(x_exact, ml.ML_COLON, 1))
    fx2 = ml.feval(f, ml.ml_get(x_exact, 1, 2))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isequal(ml.size(y), ml.ml_horzcat(3, 2))) and ml.ml_bool(ml.all(ml.isnan(ml.ml_get(y, ml.ml_colon(2, ml.ml_end(y, 0, 2)), 2)))))) and ml.ml_bool(ml.all(ml.isnan(ml.ml_get(x, ml.ml_colon(2, ml.ml_end(x, 0, 2)), 2))))), 10)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(y, ml.ML_COLON, 1), ml.ml_get(y_exact, ml.ML_COLON, 1)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(y, 1, 2), ml.ml_get(y_exact, 1, 2)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps))))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(fx1, ml.ML_COLON, 1), ml.ml_get(y_exact, ml.ML_COLON, 1)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps))))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(fx2, ml.ML_COLON, 2), ml.ml_get(y_exact, 1, 2)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))), 11)
    f = chebfun((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    g = chebfun((lambda x: ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    h = ml.max(f, g)
    h_exact = (lambda x: ml.max(ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h, xr), ml.ml_get(h_exact, xr)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), 12)
    g = chebfun((lambda x: ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    h = ml.max(f, g)
    h_exact = (lambda x: ml.max(ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), x))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h, xr), ml.ml_get(h_exact, xr)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), 13)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    g = chebfun((lambda x: ml.ml_horzcat(ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), x)), ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    h = ml.max(f, g)
    h_exact = (lambda x: ml.ml_horzcat(ml.max(ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), x))), ml.max(ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)), ml.complex(ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))))))
    err = ml.ml_sub(ml.feval(h, xr), ml.ml_get(h_exact, xr))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), 14)
    f = chebfun((lambda x: ml.ml_add(ml.ml_neg(ml.ml_power(ml.ml_sub(x, 0.1), 2)), 1)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, f, 'global')
    y = _out_0
    x = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(y, 1)), ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', f)))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(f, x), 1)), ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', f))))), 15)
    f = chebfun((lambda x: x))
    Q = ml.ml_horzcat(f, ml.ml_neg(f))
    tol = ml.ml_mtimes(ml.ml_dispatch('vscale', Q), ml.eps)
    y_a = ml.max(Q, ml.ml_empty(), 1)
    err_a = ml.norm(ml.ml_sub(y_a, ml.ml_horzcat(1, 1)), ml.Inf)
    y_q = ml.max(ml.ml_dispatch('cheb2quasi', Q), ml.ml_empty(), 1)
    err_q = ml.norm(ml.ml_sub(y_q, ml.ml_horzcat(1, 1)), ml.Inf)
    y_row = ml.max(ml.ml_transpose(Q), ml.ml_empty(), 2)
    err_row = ml.norm(ml.ml_sub(y_row, ml.ml_horzcat(1, 1)), ml.Inf)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_lt(err_a, tol)) and ml.ml_bool(ml.ml_lt(err_q, tol)))) and ml.ml_bool(ml.ml_lt(err_row, tol))), 16)
    g_a = ml.max(Q, ml.ml_empty(), 2)
    err_a = ml.norm(ml.ml_sub(ml.ml_get(g_a, xr), ml.abs(xr)), ml.Inf)
    g_q = ml.max(ml.ml_dispatch('cheb2quasi', Q), ml.ml_empty(), 2)
    err_q = ml.norm(ml.ml_sub(ml.ml_get(g_q, xr), ml.abs(xr)), ml.Inf)
    g_row = ml.max(ml.ml_transpose(Q), ml.ml_empty(), 1)
    err_row = ml.norm(ml.ml_sub(ml.ml_get(g_row, xr), ml.ml_transpose(ml.abs(xr))), ml.Inf)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_lt(err_a, tol)) and ml.ml_bool(ml.ml_lt(err_q, tol)))) and ml.ml_bool(ml.ml_lt(err_row, tol))), 17)
    try:
        y = ml.max(Q, ml.ml_empty(), 3)
        pass_ = ml.ml_set(pass_, ml.false, 18)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:max:badDim'), 18)
    try:
        y = ml.max(f, 'bad')
        pass_ = ml.ml_set(pass_, ml.false, 19)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:max:flag'), 19)
    f = chebfun(ml.ml_cell(((lambda x: ml.exp(ml.ml_mtimes(ml.ml_add(1, 1j), x))), (lambda x: ml.sec(ml.ml_mtimes(1j, ml.ml_sub(x, 0.5)))))), ml.ml_horzcat(ml.ml_neg(1), 0, 1))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, f)
    y = _out_0
    x = _out_1
    y_exact = 1
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', f))
    err1 = ml.abs(ml.ml_sub(y, y_exact))
    err2 = ml.abs(ml.ml_sub(ml.feval(f, x), y_exact))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(err1, tol)) and ml.ml_bool(ml.ml_lt(err2, tol))), 20)
    f = chebfun(7, ml.ml_horzcat(1, 3))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, f)
    y = _out_0
    x = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(y, 7)) and ml.ml_bool(ml.ml_eq(x, 2))), 21)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))))
    h = ml.max(f, 0.75)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(h, ml.ml_transpose(ml.ml_horzcat(ml.ml_neg(0.9), 0, 0.8, 0.9))), ml.ml_vertcat(ml.ml_horzcat(0.75, 0.75), ml.ml_horzcat(0.75, 1), ml.ml_horzcat(0.75, 0.75), ml.ml_horzcat(ml.sin(0.9), 0.75)))), ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', h))), 22)
    dom = ml.ml_horzcat(1, ml.Inf)
    op = (lambda x: ml.ml_times(x, ml.exp(ml.ml_neg(x))))
    f = chebfun(op, dom)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, f)
    y = _out_0
    x = _out_1
    yExact = ml.exp(ml.ml_neg(1))
    xExact = 1
    errY = ml.ml_sub(y, yExact)
    errX = ml.ml_sub(x, xExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_horzcat(errY, errX), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e3, ml.eps), ml.ml_dispatch('vscale', f))), 23)
    return pass_
