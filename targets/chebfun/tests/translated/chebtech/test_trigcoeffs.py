"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_trigcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_trigcoeffs(pref: Any = _UNSET) -> Any:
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
        p = ml.ml_dispatch('trigcoeffs', f)
        pass_ = ml.ml_set(pass_, ml.ml_le(ml.norm(p, ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), n, 1)
        f = testclass.make((lambda x: ml.ml_mtimes(3, ml.ones(ml.size(x)))), ml.ml_empty(), pref)
        p = ml.ml_dispatch('trigcoeffs', f)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(p, 3), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), n, 2)
        f = testclass.make((lambda x: ml.ml_add(1, ml.cos(ml.ml_mtimes(ml.pi, x)))), ml.ml_empty(), pref)
        p = ml.ml_dispatch('trigcoeffs', f, 3)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(p, ml.ml_ctranspose(ml.ml_horzcat(0.5, 1, 0.5))), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), n, 3)
        p = ml.ml_dispatch('trigcoeffs', f, 5)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(p, ml.ml_ctranspose(ml.ml_horzcat(0, 0.5, 1, 0.5, 0))), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), n, 4)
        p = ml.ml_dispatch('trigcoeffs', f, 1)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(p, 1), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), n, 5)
        f = testclass.make((lambda x: ml.ml_add(ml.ml_add(1, ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, 1j), ml.pi), x))), ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(1j), ml.pi), x)))), ml.ml_empty(), pref)
        p = ml.ml_dispatch('trigcoeffs', f, 5)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(p, ml.ml_ctranspose(ml.ml_horzcat(0, 1, 1, 0, 1))), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), n, 6)
        p = ml.ml_dispatch('trigcoeffs', f, 9)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(p, ml.ml_ctranspose(ml.ml_horzcat(0, 0, 0, 1, 1, 0, 1, 0, 0))), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), n, 7)
        p = ml.ml_dispatch('trigcoeffs', f, 3)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(p, ml.ml_ctranspose(ml.ml_horzcat(1, 1, 0))), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), n, 8)
        f = testclass.make((lambda x: ml.ml_horzcat(ml.ml_mtimes(3, ml.ones(ml.size(x))), ml.ml_add(1, ml.cos(ml.ml_mtimes(ml.pi, x))), ml.ml_add(ml.ml_add(1, ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, 1j), ml.pi), x))), ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(1j), ml.pi), x))))), ml.ml_empty(), pref)
        p = ml.ml_dispatch('trigcoeffs', f, 5)
        p_exact = ml.ml_vertcat(ml.ml_horzcat(0, 0, 0), ml.ml_horzcat(0, 0.5, 1), ml.ml_horzcat(3, 1, 1), ml.ml_horzcat(0, 0.5, 0), ml.ml_horzcat(0, 0, 1))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(p, ml.ML_COLON), ml.ml_get(p_exact, ml.ML_COLON)), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))), n, 9)
        p = ml.ml_dispatch('trigcoeffs', f, 7)
        p_exact = ml.ml_vertcat(ml.ml_horzcat(0, 0, 0), ml.ml_horzcat(0, 0, 0), ml.ml_horzcat(0, 0.5, 1), ml.ml_horzcat(3, 1, 1), ml.ml_horzcat(0, 0.5, 0), ml.ml_horzcat(0, 0, 1), ml.ml_horzcat(0, 0, 0))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(p, ml.ML_COLON), ml.ml_get(p_exact, ml.ML_COLON)), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))), n, 10)
        p = ml.ml_dispatch('trigcoeffs', f, 3)
        p_exact = ml.ml_vertcat(ml.ml_horzcat(0, 0.5, 1), ml.ml_horzcat(3, 1, 1), ml.ml_horzcat(0, 0.5, 0))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(p, ml.ML_COLON), ml.ml_get(p_exact, ml.ML_COLON)), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))), n, 11)
        p = ml.ml_dispatch('trigcoeffs', f, 0)
        pass_ = ml.ml_set(pass_, ml.isempty(p), n, 12)
    return pass_
