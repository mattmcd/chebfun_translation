"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_cell2mat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_cell2mat(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        pref = trigtech.techPref()
    testclass = trigtech()
    f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, 1j), ml.pi), x)))), ml.ml_empty(), pref)
    g = testclass.make((lambda x: ml.sin(ml.ml_mtimes(ml.pi, x))), ml.ml_empty(), pref)
    h = testclass.make((lambda x: ml.ml_horzcat(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, 1j), ml.pi), x)))), ml.ml_empty(), pref)
    F = ml.cell2mat(ml.ml_horzcat(g, h))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(ml.sum(ml.ml_sub(F, f)), ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))), 1)
    return pass_
