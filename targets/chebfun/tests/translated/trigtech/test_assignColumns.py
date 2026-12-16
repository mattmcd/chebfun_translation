"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_assignColumns.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_assignColumns(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    testclass = trigtech()
    f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x)))), ml.ml_empty(), pref)
    g = testclass.make((lambda x: ml.ml_horzcat(ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x))), ml.exp(ml.sin(ml.ml_mtimes(ml.pi, x))))), ml.ml_empty(), pref)
    h = ml.ml_dispatch('assignColumns', f, ml.ml_horzcat(1, 3), g)
    h_exact = (lambda x: ml.ml_horzcat(ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x))), ml.cos(ml.ml_mtimes(ml.pi, x)), ml.exp(ml.sin(ml.ml_mtimes(ml.pi, x)))))
    err = ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_getfield(h, 'ishappy')) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(3e2, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h), ml.eps)))))), 1)
    g = testclass.make((lambda x: x), ml.ml_empty(), pref)
    h = ml.ml_dispatch('assignColumns', f, 1, g)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.ml_getfield(h, 'ishappy')), 2)
    h = ml.ml_dispatch('assignColumns', f, 1, ml.ml_empty())
    h_exact = (lambda x: ml.ml_horzcat(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x))))
    err = ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(ml.ml_dispatch('vscale', h)), ml.ml_horzcat(1, 2)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(3e2, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h), ml.eps)))))), 3)
    f = testclass.make((lambda x: ml.sin(ml.ml_mtimes(ml.pi, x))))
    g = testclass.make((lambda x: ml.cos(ml.ml_mtimes(ml.pi, x))))
    h = ml.ml_dispatch('assignColumns', f, 1, g)
    pass_ = ml.ml_set(pass_, ml.isequal(h, g), 4)
    return pass_
