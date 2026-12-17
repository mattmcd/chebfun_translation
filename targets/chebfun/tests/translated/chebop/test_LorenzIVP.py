"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_LorenzIVP.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_LorenzIVP(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    dom = ml.ml_horzcat(0, 5)
    tol = 1e-14
    N = chebop((lambda t, u, v, w: ml.ml_vertcat(ml.ml_sub(ml.diff(u), ml.ml_mtimes(10, ml.ml_sub(v, u))), ml.ml_add(ml.ml_sub(ml.diff(v), ml.ml_times(u, ml.ml_sub(28, w))), v), ml.ml_add(ml.ml_sub(ml.diff(w), ml.ml_times(u, v)), ml.ml_mtimes(ml.ml_mrdivide(8, 3), w)))), dom)
    N = ml.ml_setfield(N, 'lbc', (lambda u, v, w: ml.ml_vertcat(ml.ml_sub(w, 20), ml.ml_add(v, 15), ml.ml_add(u, 14))))
    uvw = ml.ml_mldivide(N, ml.ml_vertcat(0, 0, 0))
    u = ml.ml_cell_get(uvw, 1)
    v = ml.ml_cell_get(uvw, 2)
    w = ml.ml_cell_get(uvw, 3)
    odeFun = (lambda t, y: ml.ml_vertcat(ml.ml_mtimes(10, ml.ml_sub(ml.ml_get(y, 2), ml.ml_get(y, 1))), ml.ml_sub(ml.ml_times(ml.ml_get(y, 1), ml.ml_sub(28, ml.ml_get(y, 3))), ml.ml_get(y, 2)), ml.ml_sub(ml.ml_times(ml.ml_get(y, 1), ml.ml_get(y, 2)), ml.ml_mtimes(ml.ml_mrdivide(8, 3), ml.ml_get(y, 3)))))
    opts = ml.odeset('abstol', ml.ml_mtimes(1e5, ml.eps), 'reltol', ml.ml_mtimes(100, ml.eps))
    sol = ml.ode113(odeFun, dom, ml.ml_horzcat(ml.ml_neg(14), ml.ml_neg(15), 20), opts)
    solEnd = ml.deval(sol, ml.ml_get(dom, ml.ml_end(dom, 0, 1)))
    err = ml.ml_sub(ml.ml_vertcat(ml.ml_get(u, ml.ml_end(u, 0, 1)), ml.ml_get(v, ml.ml_end(v, 0, 1)), ml.ml_get(w, ml.ml_end(w, 0, 1))), solEnd)
    pass_ = ml.ml_lt(ml.norm(err), tol)
    return pass_
