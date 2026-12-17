"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/singfun/test_restrict.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_restrict(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    a = 0.64
    b = ml.ml_neg(0.64)
    c = 1.28
    d = ml.ml_neg(1.28)
    op = (lambda a=a: (lambda x: ml.ml_times(ml.ml_power(ml.ml_add(1, x), a), ml.exp(x))))()
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(a, 0))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('sing', 'none')))
    f = singfun(op, data, pref)
    pass_ = ml.ml_set(pass_, test_spotcheck_restrict(f, op, ml.ml_horzcat(ml.ml_neg(0.2), 0.1), ml.ml_horzcat(0, 0), pref), 1)
    op = (lambda d=d: (lambda x: ml.ml_times(ml.ml_power(ml.ml_add(1, x), d), ml.sin(ml.ml_mtimes(ml.ml_mtimes(50, ml.pi), x)))))()
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(ml.ml_add(d, 1), 0))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('sing', 'none')))
    f = singfun(op, data, pref)
    pass_ = ml.ml_set(pass_, test_spotcheck_restrict(f, op, ml.ml_horzcat(ml.ml_neg(1), 0.3), ml.ml_horzcat(1, 0), pref), 2)
    op = (lambda c=c: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(1, x), c), ml.cos(x))))()
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(0, c))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('none', 'root')))
    f = singfun(op, data, pref)
    pass_ = ml.ml_set(pass_, test_spotcheck_restrict(f, op, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.7), 1), ml.ml_horzcat(0, 0), pref), 3)
    op = (lambda b=b: (lambda x: ml.ml_power(ml.ml_sub(1, x), b)))()
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(0, b))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('none', 'sing')))
    f = singfun(op, data, pref)
    pass_ = ml.ml_set(pass_, test_spotcheck_restrict(f, op, ml.ml_horzcat(ml.ml_neg(0.9), ml.ml_neg(0.3), 0.7, 1), ml.ml_horzcat(0, 1), pref), 4)
    op = (lambda b=b, d=d: (lambda x: ml.ml_times(ml.ml_times(ml.ml_power(ml.ml_add(1, x), b), ml.sin(x)), ml.ml_power(ml.ml_sub(1, x), d))))()
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(b, d))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('sing', 'sing')))
    f = singfun(op, data, pref)
    pass_ = ml.ml_set(pass_, test_spotcheck_restrict(f, op, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.9), 0.5, 0.7, 1), ml.ml_horzcat(1, 1), pref), 5)
    p = 1e-4
    op = (lambda b=b, c=c: (lambda x: ml.ml_times(ml.ml_times(ml.ml_power(ml.ml_add(1, x), b), ml.sin(x)), ml.ml_power(ml.ml_sub(1, x), ml.ml_mtimes(3, c)))))()
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(b, b))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('sing', 'root')))
    f = singfun(op, data, pref)
    pass_ = ml.ml_set(pass_, test_spotcheck_restrict(f, op, ml.ml_horzcat(ml.ml_add(ml.ml_neg(1), p), ml.ml_sub(1, p)), ml.ml_horzcat(0, 0), pref), 6)
    return pass_

def test_spotcheck_restrict(f: Any = _UNSET, fun_op: Any = _UNSET, subint: Any = _UNSET, shunlr: Any = _UNSET, pref: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    absy = ml.ml_empty()
    g = ml.ml_dispatch('restrict', f, subint)
    NumInts = ml.ml_sub(ml.length(subint), 1)
    result = ml.zeros(1, NumInts)
    if ml.ml_bool(ml.ml_eq(NumInts, 1)):
        g = ml.ml_cell((g,))
    step = 1e-4
    for j in ml.ml_iter(ml.ml_colon(1, NumInts)):
        a = ml.ml_get(subint, j)
        b = ml.ml_get(subint, ml.ml_add(j, 1))
        map = (lambda a=a, b=b: (lambda t: ml.ml_sub(ml.ml_mtimes(ml.ml_mrdivide(2, ml.ml_sub(b, a)), ml.ml_sub(t, a)), 1)))()
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(j, 1)) and ml.ml_bool(ml.ml_eq(ml.ml_get(shunlr, 1), 1)))):
            x = ml.ml_transpose(ml.linspace(ml.ml_add(a, step), b, 100))
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(j, NumInts)) and ml.ml_bool(ml.ml_eq(ml.ml_get(shunlr, 2), 1)))):
            x = ml.ml_transpose(ml.linspace(a, ml.ml_sub(b, step), 100))
        else:
            x = ml.ml_transpose(ml.linspace(a, b, 100))
        y_exact = ml.ml_get(fun_op, x)
        y_approx = ml.feval(ml.ml_cell_get(g, j), ml.ml_get(map, x))
        absy = ml.abs(y_exact)
        absy = ml.ml_set(absy, 1, ml.ml_lt(absy, 1))
        err = ml.norm(ml.abs(ml.ml_sub(y_exact, y_approx)), ml.inf)
        tol = ml.norm(ml.ml_mtimes(ml.ml_mtimes(5e4, absy), ml.eps), ml.inf)
        result = ml.ml_set(result, ml.ml_lt(err, tol), j)
    result = ml.all(result)
    return result
