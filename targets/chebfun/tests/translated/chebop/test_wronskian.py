"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_wronskian.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_wronskian(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    tol = 1e-11
    op = (lambda x, u: ml.ml_add(ml.diff(u, 2), u))
    L = chebop(op, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
    x = chebfun('x', ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
    w = ml.ml_dispatch('wronskian', L, ml.cos(x), ml.sin(x))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(w, 1), ml.inf), tol), 1)
    w = ml.ml_dispatch('wronskian', L, ml.ml_horzcat(ml.cos(x), ml.sin(x)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(w, 1), ml.inf), tol), 2)
    w = ml.ml_dispatch('wronskian', L, chebmatrix(ml.ml_cell((ml.cos(x), ml.sin(x)))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(w, 1), ml.inf), tol), 3)
    op = (lambda u: ml.ml_sub(ml.ml_add(ml.diff(u, 2), ml.ml_mtimes(4, ml.diff(u))), ml.ml_mtimes(5, u)))
    dom = ml.ml_horzcat(0, 5)
    L = chebop(op, dom)
    x = chebfun((lambda x: x), dom)
    g = ml.exp(x)
    f = ml.exp(ml.ml_mtimes(ml.ml_neg(5), x))
    w = ml.ml_dispatch('wronskian', L, f, g)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(w, ml.ml_mtimes(6, ml.exp(ml.ml_mtimes(ml.ml_neg(4), x)))), ml.inf), tol), 4)
    return pass_
