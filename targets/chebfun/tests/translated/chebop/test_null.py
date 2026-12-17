"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_null.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc1 = LazySymbol('chebfun_target.translated.chebcolloc1._class', 'chebcolloc1')
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_null(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    L = ml.ml_empty()
    N = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tol = ml.ml_mtimes(1e1, ml.ml_getfield(pref, 'bvpTol'))
    disc = ml.ml_cell((chebcolloc1, chebcolloc2, ultraS))
    pass_ = ml.zeros(3, 7)
    err = ml.zeros(3, 7)
    for k in ml.ml_iter(ml.ml_colon(1, 3)):
        pref = cheboppref()
        pref = ml.ml_setfield(pref, 'discretization', ml.ml_cell_get(disc, k))
        N = chebop((lambda u: ml.diff(u)), ml.ml_horzcat(0, ml.pi))
        V = ml.null(N, pref)
        err = ml.ml_set(err, ml.norm(ml.ml_get(N, V), 2), k, 1)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_get(err, k, 1), tol), k, 1)
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.size(V, 2), 1), k, 2)
        err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_mtimes(ml.ml_ctranspose(V), V), 1)), k, 3)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_get(err, k, 3), tol), k, 3)
        N = chebop((lambda x, u: ml.ml_sub(ml.ml_mtimes(0.2, ml.diff(u, 3)), ml.ml_times(ml.sin(ml.ml_mtimes(3, x)), ml.diff(u)))))
        N = ml.ml_setfield(N, 'rbc', 1)
        V = ml.null(N, pref)
        err = ml.ml_set(err, ml.norm(ml.ml_get(N, V), 2), k, 4)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_get(err, k, 4), ml.ml_mtimes(1e5, tol)), k, 4)
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.size(V, 2), 2), k, 5)
        err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_ctranspose(V), V), ml.eye(2)), ml.inf), k, 6)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_get(err, k, 6), tol), k, 6)
        err = ml.ml_set(err, ml.norm(ml.feval(V, 1), ml.inf), k, 7)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_get(err, k, 7), tol), k, 7)
        L = chebop((lambda x, u, v: ml.ml_vertcat(ml.ml_add(ml.diff(u), v), ml.ml_add(ml.diff(v), u))))
        V = ml.null(L, pref)
        err = ml.ml_set(err, ml.norm(ml.ml_mtimes(L, V), 2), k, 8)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_get(err, k, 8), tol), k, 8)
        err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_ctranspose(V), V), ml.eye(2)), ml.inf), k, 9)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_get(err, k, 9), tol), k, 9)
        L = chebop((lambda x, u, v, w: ml.ml_vertcat(ml.ml_add(ml.ml_add(ml.diff(u, 2), ml.diff(v)), w), ml.ml_add(ml.ml_mtimes(2, ml.diff(v, 2)), ml.diff(w)), ml.ml_add(ml.ml_times(ml.sin(x), u), ml.diff(w, 2)))))
        V = ml.null(L, pref)
        err = ml.ml_set(err, ml.norm(ml.ml_mtimes(L, V), 2), k, 10)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_get(err, k, 8), tol), k, 10)
        err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_ctranspose(V), V), ml.eye(6)), ml.inf), k, 11)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_get(err, k, 9), tol), k, 11)
        dom = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)
        L = chebop((lambda x, u: ml.ml_add(ml.ml_add(ml.diff(u, 2), ml.ml_times(ml.ml_times(ml.ml_mtimes(0.1, x), ml.ml_sub(1, ml.ml_power(x, 2))), ml.diff(u))), ml.ml_times(ml.sin(x), u))), dom)
        L = ml.ml_setfield(L, 'lbc', 0)
        L = ml.ml_setfield(L, 'rbc', ml.ml_empty())
        v = ml.null(L, pref)
        pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(v)), k, 12)
        L = chebop((lambda r, u: ml.ml_sub(ml.ml_sub(ml.ml_times(ml.ml_sub(r, 0.7), ml.diff(u, 2)), ml.diff(u)), ml.ml_mtimes(3, u))), ml.ml_horzcat(1, 10))
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.size(ml.null(L, pref), 2), 2), k, 13)
    return pass_
