"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_getValuesAtBreakpoints.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_getValuesAtBreakpoints(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    f = chebfun((lambda x: x), ml.ml_horzcat(ml.ml_neg(1), 0, 0.5, 1))
    tol = ml.eps
    vals = chebfun.getValuesAtBreakpoints(ml.ml_getfield(f, 'funs'), ml.ml_getfield(f, 'domain'))
    err = ml.abs(ml.ml_sub(vals, ml.ml_transpose(ml.ml_getfield(f, 'domain'))))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(err, tol)), 1)
    vals = chebfun.getValuesAtBreakpoints(ml.ml_getfield(f, 'funs'), ml.ml_getfield(f, 'domain'), ml.ml_cell(((lambda x: x), (lambda x: x), 1)))
    err = ml.abs(ml.ml_sub(vals, ml.ml_transpose(ml.ml_getfield(f, 'domain'))))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(err, tol)), 2)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(chebfun.getValuesAtBreakpoints(ml.ml_getfield(f, 'funs'), ml.ml_getfield(f, 'domain'), (lambda x: ml.ml_add(x, ml.ml_mtimes(100, ml.ml_eq(x, 0))))), ml.ml_transpose(ml.ml_horzcat(ml.ml_neg(1), 100, 0.5, 1)))), 3)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(chebfun.getValuesAtBreakpoints(ml.ml_getfield(f, 'funs'), ml.ml_getfield(f, 'domain'), ml.sign), ml.ml_transpose(ml.ml_horzcat(ml.ml_neg(1), 0, 1, 1)))), 4)
    dom = ml.ml_horzcat(ml.ml_neg(2), ml.ml_neg(1), 0, 1)
    op1 = (lambda x: ml.sin(x))
    op2 = (lambda x: ml.ml_rdivide(1, ml.ml_power(ml.ml_add(1, x), 0.5)))
    op3 = (lambda x: ml.ml_add(x, 1))
    op = ml.ml_cell((op1, op2, op3))
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(0, 0, ml.ml_neg(0.5), 0, 0, 0))
    vals = chebfun.getValuesAtBreakpoints(ml.ml_getfield(f, 'funs'))
    vals_exact = ml.ml_horzcat(ml.ml_get(op1, ml.ml_get(dom, 1)), ml.Inf, ml.mean(ml.ml_horzcat(ml.ml_get(op2, ml.ml_get(dom, 3)), ml.ml_get(op3, ml.ml_get(dom, 3)))), ml.ml_get(op3, ml.ml_get(dom, ml.ml_end(dom, 0, 1))))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(vals, ml.ml_horzcat(1, ml.ml_colon(3, 4))), ml.ml_transpose(ml.ml_get(vals_exact, ml.ml_horzcat(1, ml.ml_colon(3, 4))))), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.eps), ml.norm(ml.ml_get(vals_exact, ml.ml_horzcat(1, ml.ml_colon(3, 4))), ml.inf)))) and ml.ml_bool(ml.ml_eq(ml.ml_get(vals, 2), ml.Inf))), 5)
    dom = ml.ml_horzcat(ml.ml_neg(2), 0, ml.Inf)
    op1 = (lambda x: ml.ml_sub(ml.exp(x), x))
    op2 = (lambda x: ml.ml_add(0.75, ml.ml_rdivide(ml.sin(ml.ml_mtimes(10, x)), ml.exp(x))))
    op = ml.ml_cell((op1, op2))
    f = chebfun(op, dom)
    vals = chebfun.getValuesAtBreakpoints(ml.ml_getfield(f, 'funs'))
    vals_exact = ml.ml_vertcat(ml.ml_get(op1, ml.ml_get(dom, 1)), ml.mean(ml.ml_horzcat(ml.ml_get(op1, ml.ml_get(dom, 2)), ml.ml_get(op2, ml.ml_get(dom, 2)))), 0.75)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(vals, vals_exact), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e3, ml.eps), ml.ml_dispatch('vscale', f))), 6)
    return pass_
