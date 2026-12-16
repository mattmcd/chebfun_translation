"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_roots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_roots(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    testclass = trigtech()
    f = testclass.make((lambda x: ml.cos(ml.ml_mtimes(ml.ml_mtimes(5, ml.pi), x))), ml.ml_empty(), pref)
    r = ml.roots(f)
    exact = ml.ml_transpose(ml.ml_colon(ml.ml_neg(0.9), 0.9, 0.2))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(r, exact), ml.Inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.length(f)), ml.eps)), 1)
    k = 20
    f = testclass.make((lambda k=k: (lambda x: ml.sin(ml.sin(ml.ml_mtimes(ml.ml_mtimes(ml.pi, k), x)))))(), ml.ml_empty(), pref)
    r = ml.roots(f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(r, ml.ml_mrdivide(ml.ml_ctranspose(ml.ml_colon(ml.ml_neg(k), k)), k)), ml.inf), ml.ml_mtimes(ml.length(f), ml.eps)), 2)
    f = testclass.make((lambda x: ml.ml_rdivide(3, ml.ml_sub(5, ml.ml_mtimes(4, ml.cos(ml.ml_mtimes(ml.ml_mtimes(3, ml.pi), x)))))), ml.ml_empty(), pref)
    r = ml.roots(f)
    pass_ = ml.ml_set(pass_, ml.isempty(r), 3)
    f = testclass.make((lambda x: ml.ml_add(2, ml.cos(ml.ml_mtimes(ml.pi, x)))), ml.ml_empty(), pref)
    r = ml.roots(f, 'complex', 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.feval(f, r)), ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)), 4)
    f = testclass.make((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(100, ml.pi), x))))
    r1 = ml.roots(f, 'complex', 1)
    r2 = ml.roots(f)
    pass_ = ml.ml_set(pass_, ml.ml_and(ml.ml_eq(ml.numel(r1), 200), ml.ml_ge(ml.numel(r2), 201)), 5)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x)))), ml.ml_empty(), pref)
    r = ml.roots(f)
    r2 = ml.ml_transpose(ml.ml_horzcat(ml.ml_neg(1), 0, 1, ml.ml_neg(0.5), 0.5, ml.NaN))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_or(ml.ml_lt(ml.ml_sub(ml.ml_get(r, ml.ML_COLON), r2), ml.ml_mtimes(ml.ml_mtimes(10, ml.length(f)), ml.eps)), ml.isnan(r2))), 6)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)), ml.sin(ml.ml_mtimes(ml.pi, x)))), ml.ml_empty(), pref)
    r = ml.roots(f, 'complex', 1)
    r = ml.ml_get(r, ml.ML_COLON)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, ml.real(r))
    temp = _out_0
    id = _out_1
    r = ml.ml_get(r, id)
    r2 = ml.ml_transpose(ml.ml_horzcat(ml.ml_neg(0.75), ml.ml_neg(0.25), 0, 0.25, 0.75, 1, ml.NaN, ml.NaN))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_or(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(r, ml.ML_COLON), ml.sort(r2))), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.length(f)), ml.eps)), ml.isnan(r2))), 7)
    return pass_
