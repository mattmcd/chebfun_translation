"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_fov.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
fov = LazySymbol('chebfun_target.translated.fov', 'fov')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_fov(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    A = ml.ml_vertcat(ml.ml_horzcat(1, 2), ml.ml_horzcat(3, 2j))
    F = fov(A)
    err = ml.abs(ml.ml_sub(ml.max(ml.real(F)), 3.049509756796393))
    tol = ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', F)), ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1)
    B = 7
    F = fov(B)
    err = ml.norm(ml.abs(ml.ml_sub(F, 7)))
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', F)), ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 2)
    C = ml.diag(ml.ml_horzcat(ml.ml_neg(1), 1, 1j))
    F = fov(C)
    err = ml.abs(ml.ml_sub(ml.mean(F), .25j))
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', F)), ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 3)
    A = ml.ml_vertcat(ml.ml_horzcat(0, 1, 0), ml.ml_horzcat(0, 0, 0), ml.ml_horzcat(0, 0, 1))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, fov, A)
    F = _out_0
    lineSegs = _out_1
    theta = _out_2
    err = ml.norm(ml.ml_sub(theta, ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 3), ml.ml_horzcat(1, 5))), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 4)
    tmp = ml.feval(lineSegs, ml.ml_vertcat(ml.ml_neg(1), 1))
    err = ml.norm(ml.ml_sub(ml.real(tmp), ml.ml_vertcat(ml.ml_horzcat(1, 0.25), ml.ml_horzcat(0.25, 1))), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 5)
    return pass_
