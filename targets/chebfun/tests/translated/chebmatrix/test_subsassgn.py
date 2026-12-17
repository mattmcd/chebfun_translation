"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebmatrix/test_subsassgn.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_subsassgn(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    V = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    V = chebmatrix(ml.ml_cell((1, 2)))
    V = ml.ml_set(V, ml.pi, 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_cell_get(V, 1), ml.pi), 1)
    V = ml.ml_cell_set(V, ml.ml_neg(ml.pi), 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_cell_get(V, 1), ml.ml_neg(ml.pi)), 2)
    return pass_
