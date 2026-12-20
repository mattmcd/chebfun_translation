"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_linjump.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc1 = LazySymbol('chebfun_target.translated.chebcolloc1._class', 'chebcolloc1')
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
functionalBlock = LazySymbol('chebfun_target.translated.functionalBlock._class', 'functionalBlock')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_linjump() -> Any:
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    prefs = ml.ml_empty()
    res = ml.ml_empty()
    tol = 1e-8
    solver = ml.ml_cell((chebcolloc2, chebcolloc1, ultraS))
    kind = ml.ml_horzcat(2, 1, 2)
    for k in ml.ml_iter(ml.ml_colon(1, ml.length(solver))):
        domain = ml.ml_horzcat(0, 0.3, 1)
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, linop.primitiveOperators, domain)
        Z = _out_0
        I = _out_1
        D = _out_2
        C = _out_3
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, linop.primitiveFunctionals, domain)
        z = _out_0
        e = _out_1
        s = _out_2
        j = functionalBlock.jumpAt(domain)
        A = linop(ml.ml_vertcat(ml.ml_horzcat(ml.ml_mpower(D, 2), I), ml.ml_horzcat(ml.ml_neg(D), ml.ml_add(ml.ml_mpower(D, 2), I))))
        A = ml.ml_dispatch('addConstraint', A, ml.ml_horzcat(ml.ml_get(e, 0), z), ml.ml_neg(1))
        A = ml.ml_dispatch('addConstraint', A, ml.ml_horzcat(ml.ml_get(e, 1), z), 0)
        A = ml.ml_dispatch('addConstraint', A, ml.ml_horzcat(z, ml.ml_get(e, 0)), 0)
        A = ml.ml_dispatch('addConstraint', A, ml.ml_horzcat(z, ml.ml_get(e, 1)), 1)
        A = ml.ml_dispatch('addContinuity', A, ml.ml_horzcat(ml.ml_get(j, 0.3, 1), z), 2)
        A = ml.ml_dispatch('addContinuity', A, ml.ml_horzcat(z, ml.ml_get(j, 0.3, 1)), 0)
        A = ml.ml_dispatch('addContinuity', A, ml.ml_horzcat(ml.ml_get(j, 0.3, 0), z), 0)
        A = ml.ml_dispatch('addContinuity', A, ml.ml_horzcat(z, ml.ml_get(j, 0.3, 0)), 1)
        x = chebfun('x', domain, 'chebkind', ml.ml_get(kind, k))
        prefs = cheboppref()
        prefs = ml.ml_setfield(prefs, 'discretization', ml.ml_cell_get(solver, k))
        u = ml.linsolve(A, ml.ml_vertcat(x, ml.ml_mtimes(0, x)), prefs)
        J = functionalBlock.jump(0.3, domain, 0)
        err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_mtimes(J, ml.ml_cell_get(u, 2)), 1)), k, 1)
        err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_mtimes(J, ml.ml_mtimes(D, ml.ml_cell_get(u, 1))), 2)), k, 2)
        err = ml.ml_set(err, ml.abs(ml.ml_add(ml.feval(ml.ml_cell_get(u, 1), 0), 1)), k, 3)
        err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.feval(ml.ml_cell_get(u, 2), 1), 1)), k, 4)
        res = ml.ml_sub(ml.ml_add(ml.ml_mtimes(ml.ml_mpower(D, 2), ml.ml_cell_get(u, 1)), ml.ml_cell_get(u, 2)), x)
        if ml.ml_bool(ml.isa(ml.ml_cell_get(ml.ml_getfield(res, 'funs', False), 1), 'deltafun')):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(res, 'funs'), ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(res, 'funs', False), 1), 'funPart'), 1)
            res = ml.ml_setfield(res, 'funs', _nested_tmp)
        if ml.ml_bool(ml.isa(ml.ml_cell_get(ml.ml_getfield(res, 'funs', False), 2), 'deltafun')):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(res, 'funs'), ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(res, 'funs', False), 2), 'funPart'), 2)
            res = ml.ml_setfield(res, 'funs', _nested_tmp)
        err = ml.ml_set(err, ml.norm(res), k, 5)
        res = ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_neg(D), ml.ml_cell_get(u, 1)), ml.ml_mtimes(ml.ml_mpower(D, 2), ml.ml_cell_get(u, 2))), ml.ml_cell_get(u, 2))
        if ml.ml_bool(ml.isa(ml.ml_cell_get(ml.ml_getfield(res, 'funs', False), 1), 'deltafun')):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(res, 'funs'), ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(res, 'funs', False), 1), 'funPart'), 1)
            res = ml.ml_setfield(res, 'funs', _nested_tmp)
        if ml.ml_bool(ml.isa(ml.ml_cell_get(ml.ml_getfield(res, 'funs', False), 2), 'deltafun')):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(res, 'funs'), ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(res, 'funs', False), 2), 'funPart'), 2)
            res = ml.ml_setfield(res, 'funs', _nested_tmp)
        err = ml.ml_set(err, ml.norm(res), k, 6)
    pass_ = ml.ml_lt(err, tol)
    return pass_
