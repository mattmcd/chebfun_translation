"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_cellOperator.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_cellOperator() -> Any:
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    def odefun(r: Any = _UNSET, u: Any = _UNSET) -> Any:
        op = ml.ml_empty()
        for n in ml.ml_iter(ml.ml_colon(1, 2)):
            op = ml.ml_cell_set(op, ml.ml_add(ml.diff(ml.ml_cell_get(u, n), 2), ml.ml_mtimes(n, ml.ml_cell_get(u, n))), n)
        return op

    N = chebop((lambda r, u: odefun(r, u)), ml.ml_horzcat(ml.ml_neg(1), 1))
    N = ml.ml_setfield(N, 'lbc', (lambda u: ml.ml_vertcat(ml.ml_sub(ml.ml_cell_get(u, 1), 1), ml.ml_cell_get(u, 2))))
    N = ml.ml_setfield(N, 'rbc', (lambda u: ml.ml_vertcat(ml.ml_cell_get(u, 1), ml.ml_sub(ml.ml_cell_get(u, 2), 1))))
    N = ml.ml_setfield(N, 'numVars', 2)
    u = ml.ml_mldivide(N, 0)
    pass_ = (ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(N, u)), 1e-10)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.feval(ml.ml_get(ml.ml_getfield(N, 'lbc', False), u), ml.ml_neg(1))), 1e-13)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.feval(ml.ml_get(ml.ml_getfield(N, 'rbc', False), u), 1)), 1e-13)))
    return pass_
