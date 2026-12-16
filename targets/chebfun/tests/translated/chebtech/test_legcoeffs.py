"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_legcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_legcoeffs(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    tol = ml.ml_mtimes(10, ml.eps)
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        x = testclass.chebpts(3)
        f = testclass.make(ml.ml_mtimes(0.5, ml.ml_sub(ml.ml_mtimes(3, ml.ml_power(x, 2)), 1)), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('legcoeffs', f), ml.ml_ctranspose(ml.ml_horzcat(0, 0, 1))), ml.inf), tol), n, 1)
        x = testclass.chebpts(3)
        f = testclass.make(ml.ml_horzcat(ml.ml_add(1, ml.ml_mtimes(0, x)), x, ml.ml_mtimes(0.5, ml.ml_sub(ml.ml_mtimes(3, ml.ml_power(x, 2)), 1))), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('legcoeffs', f), ml.eye(3)), ml.inf), tol), n, 2)
    return pass_
