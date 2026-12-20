"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_minandmax.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_minandmax(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    f = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, chebfun())
    y = _out_0
    x = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isempty(y)) and ml.ml_bool(ml.isempty(x))), 1)
    f = chebfun((lambda x: ml.ml_times(ml.ml_add(ml.ml_sub(ml.ml_power(ml.ml_sub(x, 0.2), 3), ml.ml_sub(x, 0.2)), 1), ml.sec(ml.ml_sub(x, 0.2)))), pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f)
    y = _out_0
    x = _out_1
    y_exact = ml.ml_vertcat(0.710869767377087, 1.884217141925336)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_le(ml.abs(ml.ml_sub(y, y_exact)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))) and ml.ml_bool(ml.all(ml.ml_le(ml.abs(ml.ml_sub(ml.feval(f, x), y_exact)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps))))), 2)
    f = chebfun((lambda x: ml.ml_times(ml.ml_add(ml.ml_sub(ml.ml_power(ml.ml_sub(x, 0.2), 3), ml.ml_sub(x, 0.2)), 1), ml.sec(ml.ml_sub(x, 0.2)))), ml.linspace(ml.ml_neg(1), 1, 10), pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f)
    y = _out_0
    x = _out_1
    y_exact = ml.ml_vertcat(0.710869767377087, 1.884217141925336)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_le(ml.abs(ml.ml_sub(y, y_exact)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))) and ml.ml_bool(ml.all(ml.ml_le(ml.abs(ml.ml_sub(ml.feval(f, x), y_exact)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps))))), 3)
    f = chebfun(ml.ml_cell(((lambda x: ml.exp(ml.ml_mtimes(ml.ml_add(1, 1j), x))), (lambda x: ml.ml_sub(1, ml.ml_mrdivide(x, 10))))), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f)
    y = _out_0
    x = _out_1
    y_exact = ml.ml_vertcat(ml.exp(ml.ml_sub(ml.ml_neg(1), 1j)), 1)
    err1 = ml.abs(ml.ml_sub(y, y_exact))
    err2 = ml.abs(ml.ml_sub(ml.feval(f, x), y_exact))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_le(err1, ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))) and ml.ml_bool(ml.all(ml.ml_le(err2, ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps))))), 4)
    f = chebfun(ml.ml_cell((ml.ml_neg(1), 1, 2)), ml.ml_horzcat(ml.ml_neg(1), 0, 1, 2))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f)
    y = _out_0
    ignored = _out_1
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(y, ml.ml_vertcat(ml.ml_neg(1), 2))), 5)
    _nested_tmp = ml.ml_set(ml.ml_getfield_or_empty(f, 'pointValues'), 10, 1, 1)
    f = ml.ml_setfield(f, 'pointValues', _nested_tmp)
    _nested_tmp = ml.ml_set(ml.ml_getfield_or_empty(f, 'pointValues'), ml.ml_neg(10), 3, 1)
    f = ml.ml_setfield(f, 'pointValues', _nested_tmp)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f)
    y = _out_0
    x = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(y, ml.ml_vertcat(ml.ml_neg(10), 10)))) and ml.ml_bool(ml.all(ml.ml_eq(x, ml.ml_vertcat(1, ml.ml_neg(1)))))), 6)
    f = chebfun((lambda x: ml.ml_add(ml.ml_power(ml.sin(x), 2), ml.sin(ml.ml_power(x, 2)))), ml.ml_horzcat(0, 4))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f, 'local')
    y = _out_0
    x = _out_1
    y_exact = ml.ml_vertcat(0, 1.923771282655145, ml.ml_neg(0.342247088203205), 1.117294907913736, ml.ml_neg(0.971179645473729), 1.343997479566445, 0.284846700239241)
    x_exact = ml.ml_vertcat(0, 1.323339426259694, 2.220599667639221, 2.781195946808315, 3.308480466603983, 3.776766383330969, 4.000000000000000)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.numel(ml.ml_eq(y, 7))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(y, y_exact), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))), 7)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(10, x)), ml.cos(ml.ml_mtimes(10, x)), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0.5, 1))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f)
    y = _out_0
    x = _out_1
    y_exact = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(1), ml.exp(ml.ml_neg(1))), ml.ml_horzcat(1, 1, ml.exp(1)))
    fx = ml.feval(f, ml.ml_get(x, ml.ML_COLON))
    fx = ml.ml_horzcat(ml.ml_get(fx, ml.ml_colon(1, 2), 1), ml.ml_get(fx, ml.ml_colon(3, 4), 2), ml.ml_get(fx, ml.ml_colon(5, 6), 3))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_le(ml.abs(ml.ml_sub(ml.ml_get(y, ml.ML_COLON), ml.ml_get(y_exact, ml.ML_COLON))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))) and ml.ml_bool(ml.all(ml.ml_le(ml.abs(ml.ml_sub(ml.ml_get(fx, ml.ML_COLON), ml.ml_get(y_exact, ml.ML_COLON))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps))))), 8)
    f = chebfun((lambda x: ml.ml_horzcat(ml.exp(ml.ml_mtimes(ml.ml_add(1, 1j), x)), ml.sec(ml.ml_mtimes(1j, ml.ml_sub(x, 0.5))))), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f)
    y = _out_0
    x = _out_1
    y_exact = ml.ml_vertcat(ml.ml_horzcat(ml.exp(ml.ml_sub(ml.ml_neg(1), 1j)), ml.sec(ml.ml_neg(1.5j))), ml.ml_horzcat(ml.exp(ml.ml_add(1, 1j)), 1))
    fx = ml.feval(f, ml.ml_get(x, ml.ML_COLON))
    fx = ml.ml_horzcat(ml.ml_get(fx, ml.ml_colon(1, 2), 1), ml.ml_get(fx, ml.ml_colon(3, 4), 2))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_le(ml.abs(ml.ml_sub(ml.ml_get(y, ml.ML_COLON), ml.ml_get(y_exact, ml.ML_COLON))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))) and ml.ml_bool(ml.all(ml.ml_le(ml.abs(ml.ml_sub(ml.ml_get(fx, ml.ML_COLON), ml.ml_get(y_exact, ml.ML_COLON))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps))))), 9)
    op = (lambda x: ml.ml_add(ml.ml_power(ml.sin(x), 2), ml.sin(ml.ml_power(x, 2))))
    f = chebfun((lambda op=op: (lambda x: ml.ml_horzcat(ml.ml_get(op, x), ml.ml_get(op, ml.ml_mrdivide(x, 2)))))(), ml.ml_horzcat(0, 4))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f, 'local')
    y = _out_0
    x = _out_1
    y_exact = ml.ml_vertcat(ml.ml_horzcat(0, 0), ml.ml_horzcat(1.923771282655145, 1.923771282655145), ml.ml_horzcat(ml.ml_neg(0.342247088203205), 0.070019315123878), ml.ml_horzcat(1.117294907913736, ml.NaN), ml.ml_horzcat(ml.ml_neg(0.971179645473729), ml.NaN), ml.ml_horzcat(1.343997479566445, ml.NaN), ml.ml_horzcat(0.284846700239241, ml.NaN))
    x_exact = ml.ml_vertcat(ml.ml_horzcat(0, 0), ml.ml_horzcat(1.323339426259694, 2.646678852519388), ml.ml_horzcat(2.220599667639221, 4.000000000000000), ml.ml_horzcat(2.781195946808315, ml.NaN), ml.ml_horzcat(3.308480466603983, ml.NaN), ml.ml_horzcat(3.776766383330969, ml.NaN), ml.ml_horzcat(4.000000000000000, ml.NaN))
    fx1 = ml.feval(f, ml.ml_get(x_exact, ml.ML_COLON, 1))
    fx2 = ml.feval(f, ml.ml_get(x_exact, ml.ml_colon(1, 3), 2))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isequal(ml.size(y), ml.ml_horzcat(7, 2))) and ml.ml_bool(ml.all(ml.isnan(ml.ml_get(y, ml.ml_colon(4, ml.ml_end(y, 0, 2)), 2)))))) and ml.ml_bool(ml.all(ml.isnan(ml.ml_get(x, ml.ml_colon(4, ml.ml_end(x, 0, 2)), 2))))), 10)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(y, ml.ML_COLON, 1), ml.ml_get(y_exact, ml.ML_COLON, 1)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(y, ml.ml_colon(1, 3), 2), ml.ml_get(y_exact, ml.ml_colon(1, 3), 2)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps))))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(fx1, ml.ML_COLON, 1), ml.ml_get(y_exact, ml.ML_COLON, 1)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps))))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(fx2, ml.ML_COLON, 2), ml.ml_get(y_exact, ml.ml_colon(1, 3), 2)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))), 11)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    pow = ml.ml_neg(0.5)
    op = (lambda dom=dom, pow=pow: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), pow), ml.ml_power(ml.sin(ml.ml_mtimes(300, x)), 2))))()
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(pow, 0), 'splitting', 'on')
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f)
    y = _out_0
    x = _out_1
    y_exact = ml.ml_vertcat(0, ml.Inf)
    fx = ml.ml_get(op, x)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.max(ml.abs(ml.ml_sub(y, y_exact))), ml.ml_mtimes(1e4, ml.eps))) and ml.ml_bool(ml.ml_lt(ml.max(ml.abs(ml.ml_sub(fx, y_exact))), ml.ml_mtimes(1e4, ml.eps)))), 12)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.Inf)
    op = (lambda x: ml.ml_rdivide(ml.ml_sub(1, ml.exp(ml.ml_neg(ml.ml_power(x, 2)))), x))
    f = chebfun(op, dom)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f)
    vals = _out_0
    pos = _out_1
    vExact = ml.ml_vertcat(ml.ml_neg(0.6381726863389515), 0.6381726863389515)
    pExact = ml.ml_vertcat(ml.ml_neg(1.120906422778534), 1.120906422778534)
    errV = ml.ml_sub(vals, vExact)
    errP = ml.ml_sub(pos, pExact)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(errV, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', f)))) and ml.ml_bool(ml.ml_lt(ml.norm(errP, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', f))))), 13)
    gam = chebfun('gamma(x)', ml.ml_horzcat(ml.ml_neg(4), 4), 'blowup', 'on', 'splitting', 'on')
    mm = ml.minandmax(ml.ml_rdivide(1, gam))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(mm, ml.ml_vertcat(ml.ml_neg(1.125953228398760), 4.079508980001102))), ml.ml_mtimes(1e4, ml.eps)), 14)
    return pass_
