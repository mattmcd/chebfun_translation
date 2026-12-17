"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_ivp_chebmatrix_syntax.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_ivp_chebmatrix_syntax() -> Any:
    pass_ = ml.ml_empty()
    M = ml.ml_empty()
    N = ml.ml_empty()
    dom = ml.ml_horzcat(0, 5)
    tol = 1e-14
    N = chebop((lambda t, u, v, w: ml.ml_vertcat(ml.ml_add(ml.ml_sub(ml.ml_sub(ml.diff(u), 1), ml.ml_mtimes(ml.ml_mpower(u, 2), v)), ml.ml_mtimes(ml.ml_add(w, 1), u)), ml.ml_add(ml.ml_sub(ml.diff(v), ml.ml_mtimes(u, w)), ml.ml_mtimes(ml.ml_mpower(u, 2), v)), ml.ml_add(ml.ml_sub(ml.diff(w), 1.5), ml.ml_mtimes(w, u)))), dom)
    N = ml.ml_setfield(N, 'lbc', ml.ml_vertcat(1, 3, 4))
    uL = ml.ml_mldivide(N, 0)
    N = ml.ml_setfield(N, 'lbc', ml.ml_empty())
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(uL, ml.ml_get(dom, 1)), ml.ml_vertcat(1, 3, 4))), tol), 1)
    N = ml.ml_setfield(N, 'lbc', ml.ml_empty())
    N = ml.ml_setfield(N, 'rbc', ml.ml_vertcat(0.7, 0.9, 1.2))
    uR = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(uR, ml.ml_get(dom, ml.ml_end(dom, 0, 1))), ml.ml_vertcat(0.7, 0.9, 1.2))), tol), 2)
    M = chebop((lambda t, u: ml.ml_vertcat(ml.ml_add(ml.ml_sub(ml.ml_sub(ml.diff(ml.ml_cell_get(u, 1)), 1), ml.ml_mtimes(ml.ml_mpower(ml.ml_cell_get(u, 1), 2), ml.ml_cell_get(u, 2))), ml.ml_mtimes(ml.ml_add(ml.ml_cell_get(u, 3), 1), ml.ml_cell_get(u, 1))), ml.ml_add(ml.ml_sub(ml.diff(ml.ml_cell_get(u, 2)), ml.ml_mtimes(ml.ml_cell_get(u, 1), ml.ml_cell_get(u, 3))), ml.ml_mtimes(ml.ml_mpower(ml.ml_cell_get(u, 1), 2), ml.ml_cell_get(u, 2))), ml.ml_add(ml.ml_sub(ml.diff(ml.ml_cell_get(u, 3)), 1.5), ml.ml_mtimes(ml.ml_cell_get(u, 3), ml.ml_cell_get(u, 1))))), dom)
    M = ml.ml_setfield(M, 'lbc', (lambda u: ml.ml_vertcat(ml.ml_sub(ml.ml_cell_get(u, 1), 1), ml.ml_sub(ml.ml_cell_get(u, 2), 3), ml.ml_sub(ml.ml_cell_get(u, 3), 4))))
    vL1 = ml.ml_mldivide(M, 0)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(vL1, uL)), 0), 3)
    M = ml.ml_setfield(M, 'lbc', ml.ml_vertcat(1, 3, 4))
    vL2 = ml.ml_mldivide(M, 0)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(vL2, uL)), 0), 4)
    M = ml.ml_setfield(M, 'lbc', ml.ml_empty())
    M = ml.ml_setfield(M, 'rbc', (lambda u: ml.ml_vertcat(ml.ml_sub(ml.ml_cell_get(u, 1), 0.7), ml.ml_sub(ml.ml_cell_get(u, 2), 0.9), ml.ml_sub(ml.ml_cell_get(u, 3), 1.2))))
    vR1 = ml.ml_mldivide(M, 0)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(vR1, uR)), 0), 5)
    M = ml.ml_setfield(M, 'rbc', ml.ml_vertcat(0.7, 0.9, 1.2))
    vR2 = ml.ml_mldivide(M, 0)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(vR2, uR)), 0), 6)
    return pass_
