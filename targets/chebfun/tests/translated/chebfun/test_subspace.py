"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_subspace.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_subspace(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    A = chebfun((lambda t: ml.ml_mrdivide(ml.ml_horzcat(ml.ml_add(ml.ml_mrdivide(1, ml.sqrt(2)), ml.ml_mtimes(0, t)), ml.cos(t), ml.sin(ml.ml_mtimes(2, t)), ml.sin(ml.ml_mtimes(3, t))), ml.sqrt(ml.pi))), ml.ml_horzcat(0, 1, ml.ml_mtimes(2, ml.pi)), pref)
    f = chebfun((lambda t: ml.ml_mrdivide(ml.sin(ml.ml_mtimes(10, t)), ml.sqrt(ml.pi))), ml.ml_horzcat(0, 2, ml.ml_mtimes(2, ml.pi)), pref)
    alpha = ml.ml_horzcat(1e-10, ml.ml_mrdivide(ml.pi, 5), ml.ml_sub(ml.ml_mrdivide(ml.pi, 2), 1e-10))
    for k in ml.ml_iter(ml.ml_colon(1, ml.length(alpha))):
        B = ml.ml_add(ml.ml_mtimes(ml.cos(ml.ml_get(alpha, k)), ml.ml_get(A, ml.ML_COLON, k)), ml.ml_mtimes(ml.sin(ml.ml_get(alpha, k)), f))
        angle = ml.ml_dispatch('subspace', A, B)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(angle, ml.ml_get(alpha, k))), ml.ml_mtimes(1e3, ml.eps)), k)
        angle = ml.ml_dispatch('subspace', B, A)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_get(pass_, k)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(angle, ml.ml_get(alpha, k))), ml.ml_mtimes(1e3, ml.eps)))), k)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('subspace', ml.ml_get(A, ml.ML_COLON, ml.ml_colon(1, 2)), ml.ml_get(A, ml.ML_COLON, ml.ml_colon(3, 4))), ml.ml_mrdivide(ml.pi, 2))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', A)), ml.eps)), 4)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('subspace', ml.ml_get(A, ml.ML_COLON, ml.ml_colon(1, 3)), ml.ml_get(A, ml.ML_COLON, 4)), ml.ml_mrdivide(ml.pi, 2))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', A)), ml.eps)), 5)
    At = ml.ml_transpose(A)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('subspace', ml.ml_get(At, ml.ml_colon(1, 2), ml.ML_COLON), ml.ml_get(At, ml.ml_colon(3, 4), ml.ML_COLON)), ml.ml_mrdivide(ml.pi, 2))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', At)), ml.eps)), 6)
    return pass_
