"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_assignColumns.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_assignColumns(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_empty(), pref)
        g = testclass.make((lambda x: ml.ml_horzcat(x, ml.ml_power(x, 2))), ml.ml_empty(), pref)
        h = ml.ml_dispatch('assignColumns', f, ml.ml_horzcat(1, 3), g)
        h_exact = (lambda x: ml.ml_horzcat(x, ml.cos(x), ml.ml_power(x, 2)))
        err = ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x))
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_getfield(h, 'ishappy')) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h), ml.eps)))))), 1)
        g = testclass.make((lambda x: ml.sqrt(x)), ml.ml_empty(), pref)
        h = ml.ml_dispatch('assignColumns', f, 1, g)
        pass_ = ml.ml_set(pass_, ml.ml_not(ml.ml_getfield(h, 'ishappy')), 2)
        h = ml.ml_dispatch('assignColumns', f, 1, ml.ml_empty())
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(ml.ml_dispatch('vscale', h)), ml.ml_horzcat(1, 2))), 3)
    return pass_
