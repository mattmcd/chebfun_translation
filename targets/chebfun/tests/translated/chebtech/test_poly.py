"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_poly.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_poly(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        f = testclass.make((lambda x: ml.zeros(ml.size(x))), ml.ml_empty(), pref)
        p = ml.ml_dispatch('poly', f)
        pass_ = ml.ml_set(pass_, ml.ml_le(ml.norm(p, ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), n, 1)
        f = testclass.make((lambda x: ml.ml_mtimes(3, ml.ones(ml.size(x)))), ml.ml_empty(), pref)
        p = ml.ml_dispatch('poly', f)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(p, 3), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), n, 2)
        f = testclass.make((lambda x: ml.ml_sub(ml.ml_mtimes(6.4, x), 3j)), ml.ml_empty(), pref)
        p = ml.ml_dispatch('poly', f)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(p, ml.ml_horzcat(6.4, ml.ml_neg(3j))), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), n, 3)
        f = testclass.make((lambda x: ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_mtimes(2j, ml.ml_power(x, 5)), ml.ml_mtimes(3.2, ml.ml_power(x, 4))), ml.ml_mtimes(2, ml.ml_power(x, 2))), ml.ml_add(1.2, 3j))), ml.ml_empty(), pref)
        p = ml.ml_dispatch('poly', f)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(p, ml.ml_horzcat(2j, ml.ml_neg(3.2), 0, 2, 0, ml.ml_neg(ml.ml_add(1.2, 3j)))), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), n, 4)
        f = testclass.make((lambda x: ml.ml_horzcat(ml.ml_mtimes(3, ml.ones(ml.size(x))), ml.ml_sub(ml.ml_mtimes(6.4, x), 3j), ml.ml_add(ml.ml_sub(ml.ml_mtimes(4, ml.ml_power(x, 2)), ml.ml_mtimes(2j, x)), 3.7))), ml.ml_empty(), pref)
        p = ml.ml_dispatch('poly', f)
        p_exact = ml.ml_vertcat(ml.ml_horzcat(0, 0, 3), ml.ml_horzcat(0, 6.4, ml.ml_neg(3j)), ml.ml_horzcat(4, ml.ml_neg(2j), 3.7))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(p, ml.ML_COLON), ml.ml_get(p_exact, ml.ML_COLON)), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))), n, 5)
    return pass_
