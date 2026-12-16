"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_mat2cell.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_mat2cell(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        pref = chebtech.techPref()
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_empty(), pref)
        g = testclass.make((lambda x: ml.sin(x)), ml.ml_empty(), pref)
        h = testclass.make((lambda x: ml.ml_horzcat(ml.cos(x), ml.exp(x))), ml.ml_empty(), pref)
        F = ml.mat2cell(f, 1, ml.ml_horzcat(1, 2))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.sum(ml.ml_sub(ml.ml_cell_get(F, 1), g)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)), n, 1)
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(ml.sum(ml.ml_sub(ml.ml_cell_get(F, 2), h)), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h), ml.eps))))), n, 2)
    return pass_
