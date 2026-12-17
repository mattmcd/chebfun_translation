"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/singfun/test_minandmax.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_minandmax(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    p = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    a = 0.64
    b = ml.ml_neg(0.64)
    c = 1.28
    d = ml.ml_neg(1.28)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(a, 0))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('root', 'none')))
    f = singfun((lambda a=a: (lambda x: ml.ml_times(ml.ml_power(ml.ml_add(1, x), a), ml.exp(x))))(), data, pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f)
    y = _out_0
    x = _out_1
    y_exact = ml.ml_vertcat(0, ml.ml_mtimes(ml.ml_mpower(2, a), ml.exp(1)))
    x_exact = ml.ml_vertcat(ml.ml_neg(1), 1)
    err_x = ml.norm(ml.ml_sub(x, x_exact), ml.inf)
    err_y = ml.norm(ml.ml_sub(y, y_exact), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.ml_horzcat(err_x, err_y)), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.eps), ml.ml_dispatch('vscale', ml.ml_getfield(f, 'smoothPart')))), 1)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(ml.ml_add(d, 1), 0))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('sing', 'none')))
    f = singfun((lambda d=d: (lambda x: ml.ml_times(ml.ml_power(ml.ml_add(1, x), d), ml.sin(ml.ml_mtimes(ml.ml_mtimes(50, ml.pi), x)))))(), data, pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f)
    y = _out_0
    x = _out_1
    y_exact = ml.ml_vertcat(ml.ml_neg(92.48807414703726), ml.Inf)
    x_exact = ml.ml_vertcat(ml.ml_neg(0.9717902218389038), ml.ml_neg(1))
    err_y = ml.ml_sub(ml.ml_get(y, 1), ml.ml_get(y_exact, 1))
    err_x = ml.ml_sub(x, x_exact)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.norm(err_x, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.eps), ml.ml_dispatch('vscale', ml.ml_getfield(f, 'smoothPart'))))) and ml.ml_bool(ml.ml_lt(ml.abs(err_y), ml.ml_mtimes(ml.ml_mtimes(1e4, ml.eps), ml.ml_dispatch('vscale', ml.ml_getfield(f, 'smoothPart'))))))) and ml.ml_bool(ml.ml_eq(ml.ml_get(y, 2), ml.Inf))), 2)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(0, c))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('none', 'root')))
    f = singfun((lambda c=c: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(1, x), c), ml.cos(x))))(), data, pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f)
    y = _out_0
    x = _out_1
    y_exact = ml.ml_vertcat(0, 1.511345730595468)
    x_exact = ml.ml_vertcat(1, ml.ml_neg(0.6575681557708653))
    y_err = ml.ml_sub(y, y_exact)
    x_err = ml.ml_sub(x, x_exact)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(y_err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', ml.ml_getfield(f, 'smoothPart'))))) and ml.ml_bool(ml.ml_lt(ml.norm(x_err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', ml.ml_getfield(f, 'smoothPart')))))), 3)
    p = pref
    p = ml.ml_setfield(p, 'chebfuneps', ml.max(ml.ml_getfield(pref, 'chebfuneps'), 1e-14))
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(0, ml.ml_add(1, b)))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('none', 'root')))
    f = singfun((lambda b=b: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(1, x), b), ml.ml_sub(ml.exp(x), ml.exp(1)))))(), data, pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f)
    y = _out_0
    x = _out_1
    y_exact = ml.ml_vertcat(ml.ml_neg(1.727141310139675), 0)
    x_exact = ml.ml_vertcat(0.1651705232378299, 1)
    y_err = ml.ml_sub(y, y_exact)
    x_err = ml.ml_sub(x, x_exact)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(y_err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', ml.ml_getfield(f, 'smoothPart'))))) and ml.ml_bool(ml.ml_lt(ml.norm(x_err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e3, ml.eps), ml.ml_dispatch('vscale', ml.ml_getfield(f, 'smoothPart')))))), 4)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(b, c))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('sing', 'root')))
    f = singfun((lambda b=b, c=c: (lambda x: ml.ml_times(ml.ml_times(ml.ml_power(ml.ml_add(1, x), b), ml.sin(x)), ml.ml_power(ml.ml_sub(1, x), c))))(), data, pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f)
    y = _out_0
    x = _out_1
    y_exact = ml.ml_vertcat(ml.ml_neg(ml.Inf), 0.1636938399751735)
    x_exact = ml.ml_vertcat(ml.ml_neg(1), 0.3776091222310658)
    err_y = ml.ml_sub(ml.ml_get(y, 2), ml.ml_get(y_exact, 2))
    err_x = ml.ml_sub(x, x_exact)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.norm(err_x, ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', ml.ml_getfield(f, 'smoothPart'))))) and ml.ml_bool(ml.ml_lt(ml.abs(err_y), ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', ml.ml_getfield(f, 'smoothPart'))))))) and ml.ml_bool(ml.ml_eq(ml.ml_get(y, 1), ml.ml_neg(ml.Inf)))), 5)
    return pass_
